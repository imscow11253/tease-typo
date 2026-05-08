"""CountdownEffect 단위 테스트."""

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent
from tease_typo.effects.countdown_effect import CountdownEffect


class TestCountdownEffect:
    def test_is_subclass_of_effect(self):
        assert issubclass(CountdownEffect, Effect)

    def test_name_is_non_empty_string(self):
        assert CountdownEffect().name

    def test_description_is_non_empty_string(self):
        assert CountdownEffect().description

    def test_render_does_not_raise(self):
        CountdownEffect().render(TypoEvent(typed_command="gti"))
