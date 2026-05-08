"""install_handler — 쉘 rc 파일에 TeaseTypo 핸들러를 설치/제거한다."""

from __future__ import annotations

import os
from pathlib import Path

# TeaseTypo가 rc 파일에 삽입하는 블록의 시작/끝 마커
_MARKER_START = "# >>> TeaseTypo START <<<"
_MARKER_END = "# >>> TeaseTypo END <<<"

_BASH_HANDLER = """\
# TeaseTypo — command not found handler
command_not_found_handle() {
    tease-typo run "$1"
    return 127
}
export -f command_not_found_handle"""

_ZSH_HANDLER = """\
# TeaseTypo — command not found handler
command_not_found_handler() {
    tease-typo run "$1"
    return 127
}"""


def detect_current_shell() -> str:
    """현재 실행 중인 쉘 이름을 감지한다.

    Returns:
        'bash' 또는 'zsh'. 감지 실패 시 'bash'를 기본값으로 반환.
    """
    shell_path = os.environ.get("SHELL", "")
    if "zsh" in shell_path:
        return "zsh"
    return "bash"


def get_rc_file_path(shell: str) -> Path:
    """쉘에 맞는 rc 파일 경로를 반환한다.

    Args:
        shell: 'bash' 또는 'zsh'.

    Returns:
        rc 파일의 절대 경로.
    """
    home = Path.home()
    if shell == "zsh":
        return home / ".zshrc"
    return home / ".bashrc"


def build_handler_block(shell: str) -> str:
    """쉘에 맞는 핸들러 블록 문자열을 생성한다.

    Args:
        shell: 'bash' 또는 'zsh'.

    Returns:
        rc 파일에 삽입할 핸들러 블록 문자열.
    """
    handler = _ZSH_HANDLER if shell == "zsh" else _BASH_HANDLER
    return f"\n{_MARKER_START}\n{handler}\n{_MARKER_END}\n"


def is_already_installed(rc_path: Path) -> bool:
    """rc 파일에 TeaseTypo 핸들러가 이미 설치되어 있는지 확인한다.

    Args:
        rc_path: rc 파일 경로.

    Returns:
        이미 설치되어 있으면 True.
    """
    if not rc_path.exists():
        return False
    return _MARKER_START in rc_path.read_text()


def insert_handler_into_rc(rc_path: Path, shell: str) -> None:
    """rc 파일에 TeaseTypo 핸들러 블록을 삽입한다.

    Args:
        rc_path: rc 파일 경로.
        shell: 'bash' 또는 'zsh'.
    """
    block = build_handler_block(shell)
    with rc_path.open("a") as f:
        f.write(block)


def remove_handler_from_rc(rc_path: Path) -> bool:
    """rc 파일에서 TeaseTypo 핸들러 블록을 제거한다.

    Args:
        rc_path: rc 파일 경로.

    Returns:
        제거가 성공하면 True, 블록이 없으면 False.
    """
    if not rc_path.exists():
        return False

    content = rc_path.read_text()
    if _MARKER_START not in content:
        return False

    lines = content.splitlines(keepends=True)
    new_lines = []
    inside_block = False

    for line in lines:
        if _MARKER_START in line:
            inside_block = True
            continue
        if _MARKER_END in line:
            inside_block = False
            continue
        if not inside_block:
            new_lines.append(line)

    rc_path.write_text("".join(new_lines))
    return True
