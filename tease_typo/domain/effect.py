"""Effect ABC — 모든 효과 클래스의 추상 기반 클래스."""

from __future__ import annotations

from abc import ABC, abstractmethod

from tease_typo.domain.typo_event import TypoEvent


class Effect(ABC):
    """오타 발생 시 터미널에 표시되는 효과의 추상 기반 클래스.

    새로운 효과 유형을 추가할 때 이 클래스를 상속하고
    세 가지 추상 멤버를 구현하면 된다 (OCP).
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """효과의 고유 식별자."""

    @property
    @abstractmethod
    def description(self) -> str:
        """사람이 읽을 수 있는 효과 설명."""

    @abstractmethod
    def render(self, typo_event: TypoEvent) -> None:
        """효과를 터미널에 출력한다.

        Args:
            typo_event: 오타 이벤트 정보.
        """
