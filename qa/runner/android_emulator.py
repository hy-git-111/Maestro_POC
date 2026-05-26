from __future__ import annotations

import os
import subprocess
import time
from pathlib import Path

from qa.runner.command import resolve_command_args, run_command


class AndroidEmulatorManager:
    """Android AVD를 실행하고 adb 기준 부팅 완료까지 대기한다."""

    def __init__(self, project_root: Path, device_id: str = "emulator-5554") -> None:
        self.project_root = project_root
        self.device_id = device_id
        self._ensure_avd_home()

    def ensure_running(
        self,
        avd_name: str,
        *,
        foreground: bool = True,
        boot_timeout_sec: int = 180,
    ) -> None:
        # 이미 실행 중인 Emulator가 있으면 로컬 디버깅 상태를 유지한다.
        if self.is_device_ready():
            return

        self.start_avd(avd_name=avd_name, foreground=foreground)
        self.wait_for_boot(timeout_sec=boot_timeout_sec)

    def is_device_ready(self) -> bool:
        completed = subprocess.run(
            resolve_command_args(["adb", "devices"]),
            cwd=self.project_root,
            check=False,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
        )
        expected = f"{self.device_id}\tdevice"
        return expected in completed.stdout

    def start_avd(self, avd_name: str, *, foreground: bool) -> None:
        emulator_exe = self._resolve_android_sdk_path() / "emulator" / "emulator.exe"
        if not emulator_exe.exists():
            raise FileNotFoundError(f"emulator.exe was not found: {emulator_exe}")

        args = [str(emulator_exe), "-avd", avd_name, "-no-audio"]
        if not foreground:
            args.append("-no-window")

        subprocess.Popen(
            args,
            cwd=self.project_root,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    def wait_for_boot(self, timeout_sec: int = 180) -> None:
        run_command(["adb", "-s", self.device_id, "wait-for-device"], cwd=self.project_root)

        deadline = time.monotonic() + timeout_sec
        while time.monotonic() < deadline:
            completed = subprocess.run(
                resolve_command_args(
                    ["adb", "-s", self.device_id, "shell", "getprop", "sys.boot_completed"]
                ),
                cwd=self.project_root,
                check=False,
                text=True,
                encoding="utf-8",
                errors="replace",
                capture_output=True,
            )
            if completed.stdout.strip() == "1":
                return
            time.sleep(3)

        raise TimeoutError(f"Timed out waiting for emulator boot: {self.device_id}")

    def _ensure_avd_home(self) -> None:
        # Windows 셸에 따라 emulator.exe가 AVD 홈 경로를 못 찾는 경우가 있다.
        if os.environ.get("ANDROID_AVD_HOME"):
            return

        default_avd_home = Path.home() / ".android" / "avd"
        if default_avd_home.exists():
            os.environ["ANDROID_AVD_HOME"] = str(default_avd_home)

    def _resolve_android_sdk_path(self) -> Path:
        candidates = [
            os.environ.get("ANDROID_HOME"),
            os.environ.get("ANDROID_SDK_ROOT"),
            str(Path(os.environ.get("LOCALAPPDATA", "")) / "Android" / "Sdk"),
        ]
        for candidate in candidates:
            if candidate and Path(candidate).exists():
                return Path(candidate)

        raise FileNotFoundError("Android SDK path was not found. Set ANDROID_HOME or ANDROID_SDK_ROOT.")
