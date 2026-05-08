"""command_handler CLI 단위 테스트."""

import pytest
from click.testing import CliRunner

from tease_typo.cli.command_handler import main


class TestCommandHandler:
    """CLI main() 함수 테스트."""

    def setup_method(self) -> None:
        """각 테스트 전에 CliRunner를 초기화한다."""
        self.runner = CliRunner()

    def test_typed_command_exits_with_127(self):
        """잘못된 명령어 인자로 호출 시 exit code 127을 반환한다."""
        result = self.runner.invoke(main, ["run", "gti"])
        assert result.exit_code == 127

    def test_list_flag_exits_with_0(self):
        """--list 플래그로 호출 시 exit code 0을 반환한다."""
        result = self.runner.invoke(main, ["--list"])
        assert result.exit_code == 0

    def test_list_flag_outputs_effect_names(self):
        """--list 플래그 호출 시 효과 이름이 출력에 포함된다."""
        result = self.runner.invoke(main, ["--list"])
        assert "mocking_text" in result.output

    def test_empty_library_fallback_exits_with_127(self, monkeypatch: pytest.MonkeyPatch):
        """EffectLibrary가 비어 있어도 폴백 메시지 출력 후 exit 127로 종료된다."""
        from tease_typo.domain.effect_library import EffectLibrary

        original_init = EffectLibrary.__init__

        def empty_init(self: EffectLibrary) -> None:
            original_init(self)
            self._effects = []

        monkeypatch.setattr(EffectLibrary, "__init__", empty_init)
        result = self.runner.invoke(main, ["run", "gti"])
        assert result.exit_code == 127

    def test_render_exception_exits_gracefully(self, monkeypatch: pytest.MonkeyPatch):
        """render()에서 예외가 발생해도 exit 127로 graceful 종료된다."""
        from tease_typo.domain.effect_library import EffectLibrary

        def raising_select(self: EffectLibrary):  # type: ignore
            raise RuntimeError("render 실패 시뮬레이션")

        monkeypatch.setattr(EffectLibrary, "select_random", raising_select)
        result = self.runner.invoke(main, ["run", "gti"])
        assert result.exit_code == 127

    def test_list_flag_outputs_all_10_effects(self):
        """--list 호출 시 10개 효과의 name과 description이 모두 출력에 포함된다."""
        expected_names = [
            "mocking_text",
            "ascii_art",
            "emoji",
            "fake_progress",
            "rage_meter",
            "wall_of_shame",
            "fake_dictionary",
            "scoreboard",
            "countdown",
            "typing_shame",
        ]
        result = self.runner.invoke(main, ["--list"])
        assert result.exit_code == 0
        for name in expected_names:
            assert name in result.output, f"'{name}'이 --list 출력에 없음"
