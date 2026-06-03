import os
from pathlib import Path

from qa.flows.flow_definition import GMARKET_ORDER_PRODUCT
from qa.runner.maestro_runner import MaestroRunner


PROJECT_ROOT = Path(__file__).resolve().parents[1]
APK_PATH = Path("apk/gmarket_10.8.5.apk")
DEFAULT_AVD_NAME = "AOS16_CLI"


def _env_flag(name: str, default: bool) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.lower() in {"1", "true", "yes", "y"}


def test_order_product() -> None:
    print("[pytest] 테스트 코드 시작: G마켓 상품 주문 시나리오", flush=True)
    device_id = os.environ.get("DEVICE_ID", "emulator-5554")
    avd_name = os.environ.get("AVD_NAME", DEFAULT_AVD_NAME)
    foreground = _env_flag("AVD_FOREGROUND", True)
    boot_timeout_sec = int(os.environ.get("AVD_BOOT_TIMEOUT_SEC", "180"))

    runner = MaestroRunner(project_root=PROJECT_ROOT, device_id=device_id)
    runner.ensure_emulator(
        avd_name=avd_name,
        foreground=foreground,
        boot_timeout_sec=boot_timeout_sec,
    )
    runner.install_apk(APK_PATH)
    runner.run_flow(GMARKET_ORDER_PRODUCT)
