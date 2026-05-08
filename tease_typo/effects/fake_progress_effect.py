"""FakeProgressEffect — 가짜 진행 바 효과."""

from __future__ import annotations

import time

from rich.console import Console
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

_STEPS = [
    "오타 감지 중...",
    "오타 분석 중...",
    "창피함 계산 중...",
    "조롱 준비 중...",
    "완료 — 역시 너였어 😂",
]


class FakeProgressEffect(Effect):
    """가짜 진행 바로 오타를 '분석'하는 척하는 효과."""

    @property
    def name(self) -> str:
        return "fake_progress"

    @property
    def description(self) -> str:
        return "가짜 오타 분석 진행 바 표시"

    def render(self, typo_event: TypoEvent) -> None:
        """가짜 진행 바 효과를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        console.print(f"\n[bold red]오타 감지:[/] [yellow]'{typo_event.typed_command}'[/]\n")

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            console=console,
            transient=False,
        ) as progress:
            task = progress.add_task(_STEPS[0], total=len(_STEPS))
            for step in _STEPS:
                progress.update(task, description=step, advance=1)
                time.sleep(0.3)
