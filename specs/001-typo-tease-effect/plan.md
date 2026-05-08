# Implementation Plan: TeaseTypo — 터미널 오타 놀리기 시스템

**Branch**: `001-typo-tease-effect` | **Date**: 2026-05-07 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/001-typo-tease-effect/spec.md`

## Summary

터미널에서 잘못된 명령어(오타)를 입력했을 때, 기존 "command not found" 메시지 대신
랜덤으로 선택된 웃긴 효과(ASCII 아트, 이모지 폭탄, 가짜 진행 바 등)를 표시하여
사용자를 최대한 "열 받게" 하는 CLI 도구.

Python 3.10+, OCP 기반 ABC 아키텍처, `rich` + `pyfiglet` 라이브러리 활용.

## Technical Context

**Language/Version**: Python 3.10+
**Primary Dependencies**: `rich` (터미널 UI), `pyfiglet` (ASCII 아트), `click` (CLI 파싱)
**Storage**: N/A (효과 콘텐츠는 코드에 내장, 외부 저장소 불필요)
**Testing**: pytest, pytest-cov
**Target Platform**: macOS / Linux (bash, zsh 터미널)
**Project Type**: CLI tool (쉘 command_not_found 훅과 통합)
**Performance Goals**: 오타 감지 후 1초 이내 효과 출력 (SC-001)
**Constraints**: 오프라인 동작, GUI 없음, 터미널 세션 종료 불가, exit code 127 반환
**Scale/Scope**: 단일 사용자 로컬 터미널 도구

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| 원칙 | 게이트 | 상태 |
|------|--------|------|
| I. TDD | 모든 클래스에 테스트 먼저 작성 (Red → Green → Refactor) | ✅ 계획에 반영됨 |
| II. Python | Python 3.10+, PEP 8, pyproject.toml, ruff | ✅ Tech Context에 반영 |
| III. OOP | Effect ABC, SOLID(특히 OCP) 준수, 최대 상속 2단계 | ✅ 아키텍처에 반영됨 |
| IV. 주석 | 모든 public 클래스·메서드에 Google Style docstring | ✅ 구현 가이드에 명시 |
| V. 네이밍 | snake_case 함수·변수, PascalCase 클래스 | ✅ 구현 가이드에 명시 |

**위반 없음. Phase 0 진행 승인.**

*Post-design re-check:*

| 원칙 | 설계 결과 | 상태 |
|------|-----------|------|
| OCP | Effect ABC 상속으로 기존 코드 무수정 확장 가능 | ✅ |
| SRP | Effect(렌더링), EffectLibrary(관리), TypoHandler(오케스트레이션) 역할 분리 | ✅ |
| DIP | TypoHandler는 Effect ABC에 의존, 구체 클래스에 의존하지 않음 | ✅ |

## Project Structure

### Documentation (this feature)

```text
specs/001-typo-tease-effect/
├── plan.md              ← 이 파일
├── research.md          ← Phase 0 완료
├── data-model.md        ← Phase 1 완료
├── quickstart.md        ← Phase 1 완료
├── contracts/
│   └── cli-contract.md  ← Phase 1 완료
└── tasks.md             ← /speckit-tasks 명령으로 생성 (미생성)
```

### Source Code (repository root)

```text
tease_typo/
├── __init__.py
├── __main__.py
├── domain/
│   ├── __init__.py
│   ├── effect.py
│   ├── typo_event.py
│   └── effect_library.py
├── effects/
│   ├── __init__.py
│   ├── mocking_text_effect.py
│   ├── ascii_art_effect.py
│   ├── emoji_effect.py
│   ├── fake_progress_effect.py
│   ├── rage_meter_effect.py
│   ├── wall_of_shame_effect.py
│   ├── fake_dictionary_effect.py
│   ├── scoreboard_effect.py
│   ├── countdown_effect.py
│   └── typing_shame_effect.py
└── cli/
    ├── __init__.py
    └── command_handler.py

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_typo_event.py
│   ├── test_effect_library.py
│   ├── test_mocking_text_effect.py
│   ├── test_ascii_art_effect.py
│   ├── test_emoji_effect.py
│   ├── test_fake_progress_effect.py
│   ├── test_rage_meter_effect.py
│   ├── test_wall_of_shame_effect.py
│   ├── test_fake_dictionary_effect.py
│   ├── test_scoreboard_effect.py
│   ├── test_countdown_effect.py
│   └── test_typing_shame_effect.py
└── integration/
    ├── __init__.py
    └── test_typo_handler_flow.py

pyproject.toml
```

**Structure Decision**: 단일 프로젝트 구조. `tease_typo/` 패키지를 루트에 두고
`domain/`, `effects/`, `cli/` 레이어로 분리한다. 각 레이어는 단방향 의존성을 유지한다
(cli → domain/effects → domain).

## Architecture Detail

### 레이어 의존성 방향

```
cli/command_handler.py
    │ 의존
    ├─► domain/effect_library.py  ─► domain/effect.py (ABC)
    ├─► domain/typo_event.py
    └─► effects/*.py              ─► domain/effect.py (ABC 구현)
```

### Effect ABC 설계

```python
# tease_typo/domain/effect.py
from abc import ABC, abstractmethod
from tease_typo.domain.typo_event import TypoEvent

class Effect(ABC):
    """오타 발생 시 터미널에 표시되는 효과의 추상 기반 클래스."""

    @property
    @abstractmethod
    def name(self) -> str:
        """효과의 고유 식별자."""
        ...

    @property
    @abstractmethod
    def description(self) -> str:
        """사람이 읽을 수 있는 효과 설명."""
        ...

    @abstractmethod
    def render(self, typo_event: TypoEvent) -> None:
        """효과를 터미널에 출력한다."""
        ...
```

### TypoEvent 설계

```python
# tease_typo/domain/typo_event.py
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class TypoEvent:
    """사용자가 잘못된 명령어를 입력했을 때 생성되는 불변 값 객체."""
    typed_command: str
    occurred_at: datetime = field(default_factory=datetime.now)
```

### EffectLibrary 설계

```python
# tease_typo/domain/effect_library.py
import random
from tease_typo.domain.effect import Effect

class EffectLibrary:
    """등록된 모든 효과를 관리하고 랜덤 선택을 제공하는 컬렉션."""

    def register(self, effect: Effect) -> None: ...
    def select_random(self) -> Effect: ...  # 비어 있으면 FallbackEffect 반환
    def list_all(self) -> list[tuple[str, str]]: ...  # [(name, description)]
```

### CLI 진입점 설계

```python
# tease_typo/cli/command_handler.py
import sys
import click

@click.command()
@click.argument('typed_command', required=False)
@click.option('--list', 'list_effects', is_flag=True)
def main(typed_command: str | None, list_effects: bool) -> None:
    """TeaseTypo CLI 진입점."""
    library = build_default_library()  # 10개 효과 등록
    if list_effects:
        display_effect_list(library)
        sys.exit(0)
    if typed_command:
        event = TypoEvent(typed_command=typed_command)
        effect = library.select_random()
        effect.render(event)
    sys.exit(127)
```

### pyproject.toml 핵심 구성

```toml
[project]
name = "tease-typo"
version = "1.0.0"
requires-python = ">=3.10"
dependencies = [
    "rich>=13.0",
    "pyfiglet>=1.0",
    "click>=8.0",
]

[project.scripts]
tease-typo = "tease_typo.cli.command_handler:main"

[project.optional-dependencies]
dev = ["pytest", "pytest-cov", "ruff", "mypy"]
```

## TDD 구현 순서

각 클래스는 반드시 아래 순서를 따른다:
1. 테스트 파일 작성 (Red)
2. 최소 구현으로 테스트 통과 (Green)
3. 리팩터링 (Refactor)

구현 우선순위:
1. `TypoEvent` (가장 단순한 값 객체 — 의존성 없음)
2. `Effect` ABC + `EffectLibrary` (도메인 핵심)
3. 효과 클래스 10개 (각각 독립 구현 가능)
4. `command_handler.py` CLI (통합)
5. 쉘 설치(`install`/`uninstall`) 명령

## Complexity Tracking

> 헌법 위반 없음 — 이 섹션은 해당 없음.
