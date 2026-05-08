"""WallOfShameEffect 단위 테스트."""

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent
from tease_typo.effects.wall_of_shame_effect import WallOfShameEffect


class TestWallOfShameEffect:
    def test_is_subclass_of_effect(self):
        assert issubclass(WallOfShameEffect, Effect)

    def test_name_is_non_empty_string(self):
        assert WallOfShameEffect().name

    def test_description_is_non_empty_string(self):
        assert WallOfShameEffect().description

    def test_render_does_not_raise(self):
        WallOfShameEffect().render(TypoEvent(typed_command="gti"))
