from __future__ import annotations

import subprocess
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CommandResult:
    args: list[str]
    returncode: int
    stdout: str
    stderr: str


def run_command(args: list[str], cwd: Path, env: dict[str, str] | None = None) -> CommandResult:
    """CLI 명령을 실행하고 실패 시 stdout/stderr를 포함해 에러를 낸다."""

    resolved_args = resolve_command_args(args)
    completed = subprocess.run(
        resolved_args,
        cwd=cwd,
        env=env,
        check=False,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )

    result = CommandResult(
        args=resolved_args,
        returncode=completed.returncode,
        stdout=completed.stdout,
        stderr=completed.stderr,
    )
    if result.returncode != 0:
        command = " ".join(args)
        error_message = (
            f"Command failed with exit code {result.returncode}: {command}\n"
            f"stdout:\n{result.stdout}\n"
            f"stderr:\n{result.stderr}"
        )
        print(f"[error] {_make_console_safe(error_message)}", flush=True)
        raise RuntimeError(error_message)

    return result


def _make_console_safe(text: str) -> str:
    encoding = sys.stdout.encoding or "utf-8"
    return text.encode(encoding, errors="replace").decode(encoding, errors="replace")


def resolve_command_args(args: list[str]) -> list[str]:
    if not args:
        raise ValueError("Command args must not be empty.")

    executable = shutil.which(args[0])
    if executable is None:
        raise FileNotFoundError(f"Command was not found on PATH: {args[0]}")

    return [executable, *args[1:]]
