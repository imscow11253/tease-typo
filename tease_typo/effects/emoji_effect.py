"""EmojiEffect — 이모지 폭탄 효과."""

from __future__ import annotations

import random

from rich.console import Console
from rich.panel import Panel

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

_EMOJI_SETS = [
    "😂😂😂😂😂😂😂😂😂😂",
    "🤣🤣🤣🤣🤣🤣🤣🤣🤣🤣",
    "💀💀💀💀💀💀💀💀💀💀",
    "🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡",
    "🫵🫵🫵🫵🫵🫵🫵🫵🫵🫵",
    "😭😭😭😭😭😭😭😭😭😭",
    "🙈🙈🙈🙈🙈🙈🙈🙈🙈🙈",
]


class EmojiEffect(Effect):
    """이모지 폭탄을 화면에 뿌리는 효과."""

    @property
    def name(self) -> str:
        return "emoji_burst"

    @property
    def description(self) -> str:
        return "이모지 폭탄으로 화면을 가득 채우기"

    def render(self, typo_event: TypoEvent) -> None:
        """이모지 폭탄 효과를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        emojis = random.choice(_EMOJI_SETS)
        lines = "\n".join([emojis] * 5)
        console.print(
            Panel(
                f"{lines}\n\n[bold]'{typo_event.typed_command}'??? 진짜???[/]",
                title="[bold yellow]이모지 폭탄[/]",
                border_style="yellow",
            )
        )
