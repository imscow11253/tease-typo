"""EffectLibrary 단위 테스트."""


from tease_typo.domain.effect import Effect
from tease_typo.domain.effect_library import EffectLibrary
from tease_typo.domain.typo_event import TypoEvent


class _NamedEffect(Effect):
    """이름을 지정할 수 있는 테스트용 효과."""

    def __init__(self, name: str) -> None:
        self._name = name

    @property
    def name(self) -> str:
        return self._name

    @property
    def description(self) -> str:
        return f"{self._name} 효과"

    def render(self, typo_event: TypoEvent) -> None:
        pass


class TestEffectLibrary:
    """EffectLibrary 컬렉션 테스트."""

    def test_initial_count_is_zero(self):
        """초기 라이브러리의 효과 수는 0이다."""
        library = EffectLibrary()
        assert library.count == 0

    def test_register_increases_count(self):
        """register() 호출 시 count가 증가한다."""
        library = EffectLibrary()
        library.register(_NamedEffect("a"))
        assert library.count == 1
        library.register(_NamedEffect("b"))
        assert library.count == 2

    def test_select_random_returns_effect(self):
        """효과가 등록된 경우 select_random()이 Effect를 반환한다."""
        library = EffectLibrary()
        library.register(_NamedEffect("a"))
        effect = library.select_random()
        assert isinstance(effect, Effect)

    def test_select_random_on_empty_library_returns_fallback(self):
        """비어 있는 라이브러리에서 select_random()이 폴백 Effect를 반환한다."""
        library = EffectLibrary()
        effect = library.select_random()
        assert isinstance(effect, Effect)
        # 폴백은 예외를 던지지 않고 render()가 실행된다
        event = TypoEvent(typed_command="test")
        effect.render(event)

    def test_list_all_returns_name_description_tuples(self):
        """list_all()이 (name, description) 튜플 리스트를 반환한다."""
        library = EffectLibrary()
        library.register(_NamedEffect("first"))
        library.register(_NamedEffect("second"))
        result = library.list_all()
        assert len(result) == 2
        assert ("first", "first 효과") in result
        assert ("second", "second 효과") in result

    def test_list_all_on_empty_library_returns_empty_list(self):
        """비어 있는 라이브러리에서 list_all()이 빈 리스트를 반환한다."""
        library = EffectLibrary()
        assert library.list_all() == []

    def test_randomness_with_multiple_effects(self):
        """10개 효과 등록 후 10회 호출 시 최소 3종류 이상 다른 효과가 선택된다."""
        library = EffectLibrary()
        for i in range(10):
            library.register(_NamedEffect(f"effect_{i}"))

        selected_names = {library.select_random().name for _ in range(20)}
        assert len(selected_names) >= 3
