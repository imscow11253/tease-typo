"""EffectLibrary — 효과 컬렉션 및 랜덤 선택."""

from __future__ import annotations

import random

from rich.console import Console

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent


class _FallbackEffect(Effect):
    """효과 라이브러리가 비어 있을 때 사용하는 기본 폴백 효과."""

    @property
    def name(self) -> str:
        return "fallback"

    @property
    def description(self) -> str:
        return "기본 폴백 메시지"

    def render(self, typo_event: TypoEvent) -> None:
        """간단한 텍스트 메시지를 출력한다."""
        console = Console()
        console.print(
            f"[bold red]'{typo_event.typed_command}'[/]? "
            "[yellow]너 또 틀렸어! 🤣[/]"
        )


class EffectLibrary:
    """등록된 모든 효과를 관리하고 랜덤 선택 기능을 제공하는 컬렉션.

    OCP 준수: EffectLibrary를 수정하지 않고 새 효과를 register()로 추가한다.
    """

    def __init__(self) -> None:
        """빈 효과 라이브러리를 초기화한다."""
        self._effects: list[Effect] = []
        self._fallback: Effect = _FallbackEffect()

    @property
    def count(self) -> int:
        """등록된 효과의 수."""
        return len(self._effects)

    def register(self, effect: Effect) -> None:
        """효과를 라이브러리에 등록한다.

        Args:
            effect: 등록할 Effect 인스턴스.
        """
        self._effects.append(effect)

    def select_random(self) -> Effect:
        """등록된 효과 중 하나를 무작위로 반환한다.

        라이브러리가 비어 있으면 폴백 효과를 반환한다.

        Returns:
            무작위로 선택된 Effect 인스턴스.
        """
        if not self._effects:
            return self._fallback
        return random.choice(self._effects)

    def list_all(self) -> list[tuple[str, str]]:
        """등록된 모든 효과의 (name, description) 튜플 리스트를 반환한다.

        Returns:
            (name, description) 튜플의 리스트.
        """
        return [(effect.name, effect.description) for effect in self._effects]
