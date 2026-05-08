"""RageMeterEffect — 분노 게이지 애니메이션 효과."""

from __future__ import annotations

import time

from rich.console import Console
from rich.progress import BarColumn, Progress, TextColumn

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

_RAGE_LABELS = [
    "😐 냉정",
    "😒 짜증",
    "😠 화남",
    "😡 분노",
    "🤬 격노",
    "💥 FULL RAGE",
]


class RageMeterEffect(Effect):
    """분노 게이지가 차오르는 애니메이션 효과."""

    @property
    def name(self) -> str:
        return "rage_meter"

    @property
    def description(self) -> str:
        return "분노 게이지 FULL 애니메이션"

    def render(self, typo_event: TypoEvent) -> None:
        """분노 게이지 효과를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        console.print(
            f"\n[bold]'{typo_event.typed_command}'[/]을 보고 분노 게이지 측정 중...\n"
        )

        with Progress(
            TextColumn("{task.description}"),
            BarColumn(bar_width=40, style="red", complete_style="bold red"),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=console,
        ) as progress:
            task = progress.add_task(_RAGE_LABELS[0], total=100)
            for i in range(101):
                label_index = min(i * len(_RAGE_LABELS) // 101, len(_RAGE_LABELS) - 1)
                progress.update(task, completed=i, description=_RAGE_LABELS[label_index])
                time.sleep(0.02)

        console.print("\n[bold red]💥 분노 게이지 MAX 달성! 축하해... 🤣[/]\n")
