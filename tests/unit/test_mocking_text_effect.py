"""MockingTextEffect 단위 테스트."""

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent
from tease_typo.effects.mocking_text_effect import MockingTextEffect


class TestMockingTextEffect:
    """MockingTextEffect 효과 테스트."""

    def test_is_subclass_of_effect(self):
        """MockingTextEffect가 Effect ABC의 서브클래스다."""
        assert issubclass(MockingTextEffect, Effect)

    def test_name_returns_string(self):
        """name 프로퍼티가 비어 있지 않은 문자열을 반환한다."""
        effect = MockingTextEffect()
        assert isinstance(effect.name, str)
        assert effect.name

    def test_description_returns_string(self):
        """description 프로퍼티가 비어 있지 않은 문자열을 반환한다."""
        effect = MockingTextEffect()
        assert isinstance(effect.description, str)
        assert effect.description

    def test_render_does_not_raise(self):
        """render()가 예외 없이 실행된다."""
        effect = MockingTextEffect()
        event = TypoEvent(typed_command="gti")
        effect.render(event)  # 예외 없이 통과
