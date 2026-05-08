"""AsciiArtEffect — pyfiglet ASCII 아트 효과."""

from __future__ import annotations

import random

import pyfiglet
from rich.console import Console

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

_ASCII_TEXTS = ["NOOB", "WRONG!", "오타왕", "ㅋㅋㅋ", "GG"]
_FONTS = ["slant", "banner", "big", "standard", "doom"]
_COLORS = ["red", "yellow", "magenta", "cyan"]


class AsciiArtEffect(Effect):
    """pyfiglet로 ASCII 아트 텍스트를 생성하여 출력하는 효과."""

    @property
    def name(self) -> str:
        return "ascii_art"

    @property
    def description(self) -> str:
        return "ASCII 아트로 조롱 텍스트 출력"

    def render(self, typo_event: TypoEvent) -> None:
        """ASCII 아트 효과를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
        console = Console()
        text = random.choice(_ASCII_TEXTS)
        font = random.choice(_FONTS)
        color = random.choice(_COLORS)
        try:
            art = pyfiglet.figlet_format(text, font=font)
        except Exception:
            art = pyfiglet.figlet_format(text)
        console.print(f"[bold {color}]{art}[/]")
        console.print(f"[dim]  → '{typo_event.typed_command}' 이게 뭐야...[/]")
