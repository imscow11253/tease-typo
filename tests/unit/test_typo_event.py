"""TypoEvent 단위 테스트."""

from datetime import datetime

import pytest

from tease_typo.domain.typo_event import TypoEvent


class TestTypoEvent:
    """TypoEvent 값 객체 테스트."""

    def test_creates_with_valid_command(self):
        """유효한 명령어로 TypoEvent가 생성된다."""
        event = TypoEvent(typed_command="gti")
        assert event.typed_command == "gti"

    def test_occurred_at_is_set_automatically(self):
        """occurred_at이 생성 시 자동으로 설정된다."""
        before = datetime.now()
        event = TypoEvent(typed_command="gti")
        after = datetime.now()
        assert before <= event.occurred_at <= after

    def test_is_immutable(self):
        """TypoEvent는 생성 후 변경 불가(frozen)하다."""
        event = TypoEvent(typed_command="gti")
        with pytest.raises((AttributeError, TypeError)):
            event.typed_command = "changed"  # type: ignore

    def test_raises_value_error_for_empty_command(self):
        """빈 명령어로 생성 시 ValueError가 발생한다."""
        with pytest.raises(ValueError):
            TypoEvent(typed_command="")

    def test_raises_value_error_for_whitespace_command(self):
        """공백만 있는 명령어로 생성 시 ValueError가 발생한다."""
        with pytest.raises(ValueError):
            TypoEvent(typed_command="   ")
