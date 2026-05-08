"""TypingShameEffect 단위 테스트."""

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent
from tease_typo.effects.typing_shame_effect import TypingShameEffect


class TestTypingShameEffect:
    def test_is_subclass_of_effect(self):
        assert issubclass(TypingShameEffect, Effect)

    def test_name_is_non_empty_string(self):
        assert TypingShameEffect().name

    def test_description_is_non_empty_string(self):
        assert TypingShameEffect().description

    def test_render_does_not_raise(self):
        TypingShameEffect().render(TypoEvent(typed_command="gti"))
