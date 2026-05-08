"""MockingTextEffect — 조롱 텍스트 메시지 효과."""

from __future__ import annotations

import random

from rich.console import Console
from rich.panel import Panel

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

# 조롱 메시지 목록 — 사용자를 열 받게 만드는 메시지들
_MOCKING_MESSAGES = [
    "진짜 이게 맞다고 생각했어? 😂",
    "타자 연습부터 다시 시작하자 🤣",
    "손가락이 10개 맞아? 🖐️",
    "오늘 몇 번째 오타야? 🤦",
    "다시 한 번 생각해보자... 아니, 처음부터 생각해봐 💀",
    "이 정도면 키보드를 바꿔야 할 것 같은데? 🎹",
    "놀랍도록 창의적인 명령어네 👏",
    "그 명령어는 어느 은하에서 온 거야? 🌌",
    "주변에 아무도 없는 거 확인했지? 🙈",
    "이런 명령어가 통할 거라고 진짜 믿었어? 🎭",
]


class MockingTextEffect(Effect):
    """조롱 텍스트 메시지를 rich Panel로 표시하는 효과.

    등록된 메시지 목록에서 무작위로 하나를 선택하여
    빨간 테두리 패널 안에 출력한다.
    """

    @property
    def name(self) -> str:
        """효과 식별자."""
        return "mocking_text"

    @property
    def description(self) -> str:
        """효과 설명."""
        return "조롱 텍스트 메시지를 패널로 표시"

    def render(self, typo_event: TypoEvent) -> None:
        """조롱 메시지를 rich Panel로 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        message = random.choice(_MOCKING_MESSAGES)
        console.print(
            Panel(
                f"[bold yellow]'{typo_event.typed_command}'[/] 라고 쳤어?\n\n"
                f"[bold white]{message}[/]",
                title="[bold red]⚠ 오타 감지됨 ⚠[/]",
                border_style="red",
                padding=(1, 2),
            )
        )
