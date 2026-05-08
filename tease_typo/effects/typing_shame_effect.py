"""TypingShameEffect — 단계별 창피 텍스트 효과."""

from __future__ import annotations

import time

from rich.console import Console
from rich.rule import Rule

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

_SHAME_STAGES = [
    ("감지됨", "red", "🔍 오타 신호 감지..."),
    ("분석됨", "yellow", "🧪 오타 심각도 분석 중..."),
    ("등록됨", "magenta", "📋 오타 데이터베이스에 영구 등록..."),
    ("창피함", "bold red", "😂 창피함 수치 최고치 도달!"),
]


class TypingShameEffect(Effect):
    """단계별 창피함을 보여주는 텍스트 애니메이션 효과."""

    @property
    def name(self) -> str:
        return "typing_shame"

    @property
    def description(self) -> str:
        return "감지 → 분석 → 등록 → 창피함 단계별 텍스트 표시"

    def render(self, typo_event: TypoEvent) -> None:
        """단계별 창피 텍스트 효과를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        console.print(Rule(f"[bold]오타 처리 시작: '{typo_event.typed_command}'[/]"))
        console.print()

        for stage, color, message in _SHAME_STAGES:
            console.print(f"[{color}]▶ {stage}[/]  {message}")
            time.sleep(0.5)

        console.print()
        console.print(Rule("[bold red]처리 완료 — 오늘도 수고했어요 😅[/]"))
        console.print()
