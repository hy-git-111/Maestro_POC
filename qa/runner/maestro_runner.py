from __future__ import annotations

import os
from pathlib import Path

from qa.flows.flow_object import FlowObject
from qa.runner.android_emulator import AndroidEmulatorManager
from qa.runner.command import CommandResult, run_command


class MaestroRunner:
    """Emulator 준비, APK 설치, Maestro Flow 실행을 순서대로 조율한다."""

    def __init__(self, project_root: Path, device_id: str = "emulator-5554") -> None:
        self.project_root = project_root
        self.device_id = device_id
        self.emulator = AndroidEmulatorManager(project_root=project_root, device_id=device_id)

    def ensure_emulator(
        self,
        avd_name: str,
        *,
        foreground: bool = True,
        boot_timeout_sec: int = 180,
    ) -> None:
        self.emulator.ensure_running(
            avd_name=avd_name,
            foreground=foreground,
            boot_timeout_sec=boot_timeout_sec,
        )

    def install_apk(self, apk_path: Path) -> CommandResult:
        # APK 설치는 Maestro YAML이 아니라 실행 Runner가 담당한다.
        resolved_apk = apk_path if apk_path.is_absolute() else self.project_root / apk_path
        print(f"[pytest] 앱 재설치 시작: {resolved_apk}", flush=True)
        return run_command(
            ["adb", "-s", self.device_id, "install", "-r", str(resolved_apk)],
            cwd=self.project_root,
        )

    def run_flow(self, flow: FlowObject) -> CommandResult:
        # UI 조작과 assertion은 Maestro Flow에 위임한다.
        flow_path = flow.resolve_from(self.project_root)
        print(f"[maestro] 시나리오 시작: {flow.name} ({flow_path})", flush=True)
        env_args: list[str] = []
        for name in ("GMARKET_ID", "GMARKET_PASSWORD"):
            value = os.environ.get(name)
            if value is not None:
                env_args.extend(["-e", f"{name}={value}"])

        return run_command(
            ["maestro", "--device", self.device_id, "test", *env_args, str(flow_path)],
            cwd=self.project_root,
        )
