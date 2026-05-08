"""CountdownEffect — 카운트다운 효과."""

from __future__ import annotations

import time

from rich.console import Console

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

_COUNTDOWN_SECONDS = 3
_MESSAGES = [
    "올바른 명령어를 입력하지 않으면...",
    "진짜로 아무 일도 안 일어나지만...",
    "그래도 쫄려라! 🤣",
]


class CountdownEffect(Effect):
    """카운트다운 후 반전 메시지를 보여주는 효과."""

    @property
    def name(self) -> str:
        return "countdown"

    @property
    def description(self) -> str:
        return "긴장감 조성 카운트다운 + 반전 메시지"

    def render(self, typo_event: TypoEvent) -> None:
        """카운트다운 효과를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        console.print(
            f"\n[bold yellow]⚠ '{typo_event.typed_command}' 오타 감지! ⚠[/]\n"
        )
        for msg in _MESSAGES:
            console.print(f"[dim]{msg}[/]")
            time.sleep(0.4)

        console.print()
        for i in range(_COUNTDOWN_SECONDS, 0, -1):
            console.print(f"[bold red]{i}...[/]", end="\r")
            time.sleep(0.6)

        console.print("[bold green]💥 아무 일도 안 일어났잖아! 속았지? ㅋㅋ[/]\n")
