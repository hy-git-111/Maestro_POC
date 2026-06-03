from pathlib import Path

from qa.flows.flow_object import FlowObject


# 실행 가능한 Maestro Flow 정의를 모아둔다.
GMARKET_LAUNCH_SANITY = FlowObject(
    case_id="TC-SANITY-GMARKET-001",
    name="G마켓 앱 진입 확인",
    flow_path=Path("maestro/flows/sanity/gmarket_launch.yaml"),
    test_type="sanity",
    priority="P1",
    tags=["sanity", "gmarket", "launch"],
)

GMARKET_ORDER_PRODUCT = FlowObject(
    case_id="TC-SCENARIO-GMARKET-PAYMENT-001",
    name="G마켓 상품 주문",
    flow_path=Path("maestro/flows/scenario/order_scenario.yaml"),
    test_type="scenario",
    priority="P1",
    tags=["scenario", "gmarket", "purchase", "order"],
)
