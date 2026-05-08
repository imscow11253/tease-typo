"""ScoreboardEffect — 가짜 오타 스코어보드 효과."""

from __future__ import annotations

import random

from rich.console import Console
from rich.table import Table

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

_FAKE_USERS = [
    ("정확한손가락", 0),
    ("타자왕", 1),
    ("키보드마스터", 2),
    ("빠른손", 0),
    ("당신", None),  # 플레이스홀더
    ("느린손", 5),
    ("오타제조기", 23),
    ("초보중의초보", 47),
]


class ScoreboardEffect(Effect):
    """가짜 오타 스코어보드를 보여주는 효과."""

    @property
    def name(self) -> str:
        return "scoreboard"

    @property
    def description(self) -> str:
        return "가짜 오타 횟수 스코어보드 표시"

    def render(self, typo_event: TypoEvent) -> None:
        """가짜 스코어보드를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        fake_count = random.randint(50, 999)

        table = Table(
            title="🏆 오타 명예의 전당 (이번 달)",
            show_header=True,
            header_style="bold magenta",
        )
        table.add_column("순위", justify="right", style="dim", width=6)
        table.add_column("사용자", style="cyan")
        table.add_column("오타 수", justify="right", style="bold")

        for rank, (user, count) in enumerate(_FAKE_USERS, 1):
            if user == "당신":
                table.add_row(
                    str(rank),
                    f"[bold red]→ {user} ←[/]",
                    f"[bold red]{fake_count}[/]",
                )
            else:
                table.add_row(str(rank), user, str(count))

        console.print(table)
        cmd = typo_event.typed_command
        console.print(
            f"\n[bold red]축하합니다! '{cmd}' 덕분에 {fake_count}위 달성! 🎉[/]\n"
        )
