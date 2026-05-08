"""install_handler 단위 테스트."""

from pathlib import Path

import pytest

from tease_typo.cli.install_handler import (
    build_handler_block,
    detect_current_shell,
    get_rc_file_path,
    insert_handler_into_rc,
    is_already_installed,
    remove_handler_from_rc,
)


class TestDetectCurrentShell:
    """쉘 감지 테스트."""

    def test_detects_zsh(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """SHELL 환경변수에 zsh가 있으면 'zsh'를 반환한다."""
        monkeypatch.setenv("SHELL", "/bin/zsh")
        assert detect_current_shell() == "zsh"

    def test_detects_bash(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """SHELL 환경변수에 bash가 있으면 'bash'를 반환한다."""
        monkeypatch.setenv("SHELL", "/bin/bash")
        assert detect_current_shell() == "bash"

    def test_defaults_to_bash_when_unknown(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """SHELL 환경변수가 없으면 'bash'를 기본값으로 반환한다."""
        monkeypatch.delenv("SHELL", raising=False)
        assert detect_current_shell() == "bash"


class TestGetRcFilePath:
    """rc 파일 경로 반환 테스트."""

    def test_returns_zshrc_for_zsh(self) -> None:
        """.zshrc 경로를 반환한다."""
        path = get_rc_file_path("zsh")
        assert path.name == ".zshrc"

    def test_returns_bashrc_for_bash(self) -> None:
        """.bashrc 경로를 반환한다."""
        path = get_rc_file_path("bash")
        assert path.name == ".bashrc"


class TestBuildHandlerBlock:
    """핸들러 블록 생성 테스트."""

    def test_bash_block_contains_correct_function_name(self) -> None:
        """bash 블록에 'command_not_found_handle' 함수명이 포함된다."""
        block = build_handler_block("bash")
        assert "command_not_found_handle()" in block
        assert "export -f command_not_found_handle" in block

    def test_zsh_block_contains_correct_function_name(self) -> None:
        """zsh 블록에 'command_not_found_handler' 함수명이 포함된다."""
        block = build_handler_block("zsh")
        assert "command_not_found_handler()" in block


class TestInsertAndRemoveHandler:
    """rc 파일 삽입/제거 테스트."""

    def test_insert_adds_handler_to_file(self, tmp_path: Path) -> None:
        """핸들러 블록이 rc 파일에 삽입된다."""
        rc = tmp_path / ".bashrc"
        rc.write_text("# 기존 내용\n")
        insert_handler_into_rc(rc, "bash")
        content = rc.read_text()
        assert "command_not_found_handle" in content

    def test_is_already_installed_returns_true_after_insert(self, tmp_path: Path) -> None:
        """삽입 후 is_already_installed()가 True를 반환한다."""
        rc = tmp_path / ".bashrc"
        rc.write_text("")
        insert_handler_into_rc(rc, "bash")
        assert is_already_installed(rc) is True

    def test_is_already_installed_returns_false_for_clean_file(self, tmp_path: Path) -> None:
        """설치되지 않은 rc 파일에서 is_already_installed()가 False를 반환한다."""
        rc = tmp_path / ".bashrc"
        rc.write_text("# 기존 내용\n")
        assert is_already_installed(rc) is False

    def test_remove_deletes_handler_block(self, tmp_path: Path) -> None:
        """remove_handler_from_rc()가 핸들러 블록을 제거한다."""
        rc = tmp_path / ".bashrc"
        rc.write_text("# 기존 내용\n")
        insert_handler_into_rc(rc, "bash")
        result = remove_handler_from_rc(rc)
        assert result is True
        assert "command_not_found_handle" not in rc.read_text()

    def test_remove_preserves_other_content(self, tmp_path: Path) -> None:
        """remove 후 핸들러 블록 외의 내용은 보존된다."""
        rc = tmp_path / ".bashrc"
        rc.write_text("# 기존 내용\n")
        insert_handler_into_rc(rc, "bash")
        remove_handler_from_rc(rc)
        assert "# 기존 내용" in rc.read_text()

    def test_remove_returns_false_when_not_installed(self, tmp_path: Path) -> None:
        """설치되지 않은 경우 remove_handler_from_rc()가 False를 반환한다."""
        rc = tmp_path / ".bashrc"
        rc.write_text("# 기존 내용\n")
        assert remove_handler_from_rc(rc) is False
