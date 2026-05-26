from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class FlowObject:
    """Python Runner가 어떤 Maestro Flow를 실행할지 알기 위한 메타데이터."""

    case_id: str
    name: str
    flow_path: Path
    test_type: str
    priority: str
    tags: list[str] = field(default_factory=list)

    def resolve_from(self, project_root: Path) -> Path:
        # Flow 경로는 PC가 달라도 동작하도록 프로젝트 기준 상대경로로 둔다.
        path = self.flow_path
        if path.is_absolute():
            return path
        return project_root / path
