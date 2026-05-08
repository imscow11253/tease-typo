"""WallOfShameEffect — 오타 명령어 대형 강조 패널 효과."""

from __future__ import annotations

from rich.align import Align
from rich.console import Console
from rich.panel import Panel

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent


class WallOfShameEffect(Effect):
    """오타 명령어를 빨간 대형 패널로 강조하는 효과."""

    @property
    def name(self) -> str:
        return "wall_of_shame"

    @property
    def description(self) -> str:
        return "오타 명령어를 빨간 대형 패널로 강조"

    def render(self, typo_event: TypoEvent) -> None:
        """오타 강조 패널을 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        cmd = typo_event.typed_command
        shame_text = Align.center(
            f"[bold white on red]  {cmd}  [/]\n\n"
            "[bold yellow]이 명령어는 어디서 왔나요?\n"
            "사전에도 없고, 터미널에도 없고,\n"
            "우주 어디에도 존재하지 않습니다. 🌌[/]"
        )
        console.print(
            Panel(
                shame_text,
                title="[bold red]🚨 수치의 벽 🚨[/]",
                border_style="bold red",
                padding=(1, 4),
            )
        )
