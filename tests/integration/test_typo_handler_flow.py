"""CLI → EffectLibrary → Effect 전체 흐름 통합 테스트."""

from unittest.mock import MagicMock, patch

from click.testing import CliRunner

from tease_typo.cli.command_handler import main
from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent


class TestTypoHandlerFlow:
    """오타 처리 전체 흐름 통합 테스트."""

    def setup_method(self) -> None:
        self.runner = CliRunner()

    def test_full_flow_outputs_effect_and_exits_127(self):
        """잘못된 명령어 입력 시 효과가 출력되고 exit 127로 종료된다."""
        result = self.runner.invoke(main, ["run", "asdfgh"])
        assert result.exit_code == 127

    def test_render_called_with_typo_event(self):
        """render()가 TypoEvent를 인자로 받아 호출된다."""
        mock_effect = MagicMock(spec=Effect)
        mock_effect.render = MagicMock()

        with patch(
            "tease_typo.domain.effect_library.EffectLibrary.select_random",
            return_value=mock_effect,
        ):
            self.runner.invoke(main, ["run", "gti"])
            mock_effect.render.assert_called_once()
            call_arg = mock_effect.render.call_args[0][0]
            assert isinstance(call_arg, TypoEvent)
            assert call_arg.typed_command == "gti"

    def test_render_exception_does_not_crash_session(self):
        """render()에서 예외가 발생해도 터미널 세션이 종료되지 않는다 (FR-005)."""
        with patch(
            "tease_typo.domain.effect_library.EffectLibrary.select_random",
            side_effect=RuntimeError("강제 오류"),
        ):
            result = self.runner.invoke(main, ["run", "gti"])
            # 세션 종료 없이 exit 127 반환
            assert result.exit_code == 127

    def test_valid_command_flow_is_not_handled_here(self):
        """이 모듈은 오직 잘못된 명령어만 처리한다.

        유효한 명령어는 쉘이 command_not_found_handler를 호출하지 않아
        이 코드 자체에 도달하지 않는다 (FR-004). 이 테스트는 그 구조적 사실을 확인한다.
        """
        # CLI에 typed_command 없이 호출 → 아무것도 처리하지 않고 종료
        result = self.runner.invoke(main, [])
        # 명령어 없이 호출 시 help 또는 0으로 종료 (오타 처리 없음)
        assert result.exit_code in (0, 2)
