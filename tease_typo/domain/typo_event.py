"""TypoEvent — 오타 이벤트 값 객체."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class TypoEvent:
    """사용자가 잘못된 명령어를 입력했을 때 생성되는 불변 값 객체.

    Args:
        typed_command: 사용자가 입력한 잘못된 명령어. 비어 있으면 안 된다.
        occurred_at: 이벤트 발생 시각. 기본값은 생성 시각.

    Raises:
        ValueError: typed_command가 비어 있거나 공백만 있을 때.
    """

    typed_command: str
    occurred_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """생성 후 유효성 검사를 수행한다."""
        if not self.typed_command or not self.typed_command.strip():
            raise ValueError("typed_command는 비어 있을 수 없습니다.")
