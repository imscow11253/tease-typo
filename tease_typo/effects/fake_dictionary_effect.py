"""FakeDictionaryEffect — 가짜 사전 검색 효과."""

from __future__ import annotations

import random

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

_FAKE_DEFINITIONS = [
    "초보 사용자가 무의식적으로 생성하는 의미 없는 문자열.",
    "키보드 위에 손을 올려놓고 무작위로 두드렸을 때 나오는 결과물.",
    "터미널 신이 인간에게 내리는 시험. 대부분 실패함.",
    "존재하지 않는 명령어의 학술적 표현. 발음 불가.",
    "사용자가 스스로 천재라고 착각할 때 자연 발생하는 현상.",
]

_USAGE_EXAMPLES = [
    "예: '나는 오늘도 {cmd}를 쳤다. 역시 안 된다.'",
    "예: '{cmd}를 검색하면 아무것도 나오지 않는다. 당연히.'",
    "예: '동료가 {cmd}를 쳤을 때 나는 모르는 척했다.'",
]


class FakeDictionaryEffect(Effect):
    """오타를 가짜 사전에서 검색하여 결과를 보여주는 효과."""

    @property
    def name(self) -> str:
        return "fake_dictionary"

    @property
    def description(self) -> str:
        return "오타 명령어의 가짜 사전 검색 결과 표시"

    def render(self, typo_event: TypoEvent) -> None:
        """가짜 사전 검색 효과를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        cmd = typo_event.typed_command
        definition = random.choice(_FAKE_DEFINITIONS)
        usage = random.choice(_USAGE_EXAMPLES).format(cmd=cmd)

        table = Table(show_header=False, box=None, padding=(0, 1))
        table.add_column("key", style="bold cyan", width=12)
        table.add_column("value", style="white")
        table.add_row("표제어", f"[bold yellow]{cmd}[/] [dim](n.)[/]")
        table.add_row("발음", f"[dim]/{cmd}/ (발음 불가)[/]")
        table.add_row("뜻", definition)
        table.add_row("용례", f"[italic]{usage}[/]")
        table.add_row("동의어", "[dim]실수, 망신, 창피[/]")

        console.print(
            Panel(
                table,
                title="[bold blue]📖 TeaseTypo 사전[/]",
                border_style="blue",
                padding=(1, 2),
            )
        )
