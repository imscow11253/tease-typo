"""command_handler — TeaseTypo CLI 진입점."""

from __future__ import annotations

import sys

import click
from rich.console import Console
from rich.table import Table

from tease_typo.cli.install_handler import (
    detect_current_shell,
    get_rc_file_path,
    insert_handler_into_rc,
    is_already_installed,
    remove_handler_from_rc,
)
from tease_typo.domain.effect_library import EffectLibrary
from tease_typo.domain.typo_event import TypoEvent
from tease_typo.effects.ascii_art_effect import AsciiArtEffect
from tease_typo.effects.countdown_effect import CountdownEffect
from tease_typo.effects.emoji_effect import EmojiEffect
from tease_typo.effects.fake_dictionary_effect import FakeDictionaryEffect
from tease_typo.effects.fake_progress_effect import FakeProgressEffect
from tease_typo.effects.mocking_text_effect import MockingTextEffect
from tease_typo.effects.rage_meter_effect import RageMeterEffect
from tease_typo.effects.scoreboard_effect import ScoreboardEffect
from tease_typo.effects.typing_shame_effect import TypingShameEffect
from tease_typo.effects.wall_of_shame_effect import WallOfShameEffect


def _build_default_library() -> EffectLibrary:
    """기본 효과 라이브러리를 구성하여 반환한다.

    Returns:
        10개의 효과가 등록된 EffectLibrary.
    """
    library = EffectLibrary()
    library.register(MockingTextEffect())
    library.register(AsciiArtEffect())
    library.register(EmojiEffect())
    library.register(FakeProgressEffect())
    library.register(RageMeterEffect())
    library.register(WallOfShameEffect())
    library.register(FakeDictionaryEffect())
    library.register(ScoreboardEffect())
    library.register(CountdownEffect())
    library.register(TypingShameEffect())
    return library


@click.group(invoke_without_command=True)
@click.option("--list", "list_effects", is_flag=True, help="사용 가능한 효과 목록 출력")
@click.pass_context
def main(ctx: click.Context, list_effects: bool) -> None:
    """TeaseTypo — 터미널 오타 발생 시 웃긴 효과로 사용자를 놀린다."""
    if list_effects:
        _display_effect_list(_build_default_library())
        sys.exit(0)


@main.command(hidden=True)
@click.argument("typed_command")
def run(typed_command: str) -> None:
    """쉘 핸들러가 호출하는 내부 커맨드 — 오타 효과를 렌더링한다."""
    _handle_typo(typed_command, _build_default_library())
    sys.exit(127)


def _handle_typo(typed_command: str, library: EffectLibrary) -> None:
    """오타 이벤트를 처리하고 랜덤 효과를 렌더링한다.

    render() 내부 오류가 발생해도 터미널 세션을 종료하지 않는다 (FR-005).

    Args:
        typed_command: 사용자가 입력한 잘못된 명령어.
        library: 효과 라이브러리.
    """
    try:
        event = TypoEvent(typed_command=typed_command)
        effect = library.select_random()
        effect.render(event)
    except Exception:
        # 어떤 오류도 터미널 세션을 망가뜨리면 안 된다 (FR-005)
        console = Console(stderr=True)
        console.print("[dim]TeaseTypo: 효과 표시 중 오류 발생[/]")


def _display_effect_list(library: EffectLibrary) -> None:
    """등록된 효과 목록을 터미널에 출력한다.

    Args:
        library: 효과 라이브러리.
    """
    console = Console()
    effects = library.list_all()

    table = Table(title=f"Available effects ({len(effects)})", show_header=True)
    table.add_column("Name", style="cyan")
    table.add_column("Description", style="white")

    for name, description in effects:
        table.add_row(name, description)

    console.print(table)


@main.command()
@click.option("--shell", type=click.Choice(["bash", "zsh"]), default=None,
              help="설치할 쉘 (기본: 현재 쉘 자동 감지)")
def install(shell: str | None) -> None:
    """TeaseTypo 쉘 핸들러를 rc 파일에 설치한다."""
    console = Console()
    target_shell = shell or detect_current_shell()
    rc_path = get_rc_file_path(target_shell)

    if is_already_installed(rc_path):
        console.print(f"[yellow]TeaseTypo가 이미 {rc_path}에 설치되어 있습니다.[/]")
        return

    insert_handler_into_rc(rc_path, target_shell)
    console.print(f"[green]✓ TeaseTypo가 {rc_path}에 설치되었습니다.[/]")
    console.print(f"[dim]적용하려면: source {rc_path}[/]")


@main.command()
@click.option("--shell", type=click.Choice(["bash", "zsh"]), default=None,
              help="제거할 쉘 (기본: 현재 쉘 자동 감지)")
def uninstall(shell: str | None) -> None:
    """TeaseTypo 쉘 핸들러를 rc 파일에서 제거한다."""
    console = Console()
    target_shell = shell or detect_current_shell()
    rc_path = get_rc_file_path(target_shell)

    if remove_handler_from_rc(rc_path):
        console.print(f"[green]✓ TeaseTypo가 {rc_path}에서 제거되었습니다.[/]")
        console.print(f"[dim]적용하려면: source {rc_path}[/]")
    else:
        console.print(f"[yellow]TeaseTypo가 {rc_path}에 설치되어 있지 않습니다.[/]")
