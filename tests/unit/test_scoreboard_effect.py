"""ScoreboardEffect 단위 테스트."""

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent
from tease_typo.effects.scoreboard_effect import ScoreboardEffect


class TestScoreboardEffect:
    def test_is_subclass_of_effect(self):
        assert issubclass(ScoreboardEffect, Effect)

    def test_name_is_non_empty_string(self):
        assert ScoreboardEffect().name

    def test_description_is_non_empty_string(self):
        assert ScoreboardEffect().description

    def test_render_does_not_raise(self):
        ScoreboardEffect().render(TypoEvent(typed_command="gti"))
