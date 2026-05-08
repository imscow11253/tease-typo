"""FakeProgressEffect 단위 테스트."""

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent
from tease_typo.effects.fake_progress_effect import FakeProgressEffect


class TestFakeProgressEffect:
    def test_is_subclass_of_effect(self):
        assert issubclass(FakeProgressEffect, Effect)

    def test_name_is_non_empty_string(self):
        assert FakeProgressEffect().name

    def test_description_is_non_empty_string(self):
        assert FakeProgressEffect().description

    def test_render_does_not_raise(self):
        FakeProgressEffect().render(TypoEvent(typed_command="gti"))
