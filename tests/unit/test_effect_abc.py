"""Effect ABC 계약 테스트."""

from abc import ABC

import pytest

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent


class _StubEffect(Effect):
    """테스트용 구체 스텁 클래스."""

    @property
    def name(self) -> str:
        return "stub"

    @property
    def description(self) -> str:
        return "스텁 효과"

    def render(self, typo_event: TypoEvent) -> None:
        pass


class _IncompleteEffect(Effect):
    """name만 구현한 불완전한 스텁."""

    @property
    def name(self) -> str:
        return "incomplete"


class TestEffectAbc:
    """Effect ABC 계약 검증 테스트."""

    def test_effect_is_abstract(self):
        """Effect는 추상 클래스여서 직접 인스턴스화할 수 없다."""
        with pytest.raises(TypeError):
            Effect()  # type: ignore

    def test_incomplete_subclass_cannot_be_instantiated(self):
        """추상 메서드를 모두 구현하지 않으면 인스턴스화 불가."""
        with pytest.raises(TypeError):
            _IncompleteEffect()  # type: ignore

    def test_complete_subclass_can_be_instantiated(self):
        """모든 추상 메서드를 구현하면 인스턴스화된다."""
        effect = _StubEffect()
        assert effect is not None

    def test_name_property_returns_string(self):
        """name 프로퍼티가 문자열을 반환한다."""
        effect = _StubEffect()
        assert isinstance(effect.name, str)
        assert effect.name == "stub"

    def test_description_property_returns_string(self):
        """description 프로퍼티가 문자열을 반환한다."""
        effect = _StubEffect()
        assert isinstance(effect.description, str)

    def test_render_accepts_typo_event(self):
        """render()가 TypoEvent를 인자로 받아 예외 없이 실행된다."""
        effect = _StubEffect()
        event = TypoEvent(typed_command="gti")
        effect.render(event)  # 예외 없이 통과

    def test_effect_is_abc_subclass(self):
        """Effect가 ABC를 상속한다."""
        assert issubclass(Effect, ABC)
