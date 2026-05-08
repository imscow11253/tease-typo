"""FakeDictionaryEffect 단위 테스트."""

from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent
from tease_typo.effects.fake_dictionary_effect import FakeDictionaryEffect


class TestFakeDictionaryEffect:
    def test_is_subclass_of_effect(self):
        assert issubclass(FakeDictionaryEffect, Effect)

    def test_name_is_non_empty_string(self):
        assert FakeDictionaryEffect().name

    def test_description_is_non_empty_string(self):
        assert FakeDictionaryEffect().description

    def test_render_does_not_raise(self):
        FakeDictionaryEffect().render(TypoEvent(typed_command="gti"))
