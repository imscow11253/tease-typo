---
description: "Task list for TeaseTypo — 터미널 오타 놀리기 시스템"
---

# Tasks: TeaseTypo — 터미널 오타 놀리기 시스템

**Input**: Design documents from `specs/001-typo-tease-effect/`
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, contracts/cli-contract.md ✅

**Tests**: TDD는 헌법 Principle I에 의해 NON-NEGOTIABLE. 모든 구현 태스크 앞에 테스트 태스크가 선행된다.

**Organization**: 유저 스토리별로 그룹화되어 각 스토리를 독립적으로 구현·테스트 가능.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: 병렬 실행 가능 (다른 파일, 의존성 없음)
- **[Story]**: 해당 유저 스토리 (US1, US2, US3)
- 모든 파일 경로는 프로젝트 루트 기준으로 명시

## Path Conventions

- 소스: `tease_typo/` (패키지 루트)
- 테스트: `tests/unit/`, `tests/integration/`
- 패키지 설정: `pyproject.toml`

---

## Phase 1: Setup — 프로젝트 초기화

**Purpose**: Python 패키지 구조 및 의존성 설정

- [X] T001 `pyproject.toml` 생성 — rich, pyfiglet, click 의존성, tease-typo CLI 진입점, dev 의존성(pytest, pytest-cov, ruff, mypy) 포함
- [X] T002 [P] `tease_typo/` 패키지 디렉토리 구조 생성 — `tease_typo/__init__.py`, `tease_typo/domain/__init__.py`, `tease_typo/effects/__init__.py`, `tease_typo/cli/__init__.py`, `tease_typo/__main__.py`
- [X] T003 [P] `tests/` 디렉토리 구조 생성 — `tests/__init__.py`, `tests/unit/__init__.py`, `tests/integration/__init__.py`

**Checkpoint**: `pip install -e ".[dev]"` 성공, `pytest` 실행 시 "no tests" 상태

---

## Phase 2: Foundational — 도메인 레이어

**Purpose**: 모든 유저 스토리가 공유하는 핵심 도메인 클래스

**⚠️ CRITICAL**: 이 phase가 완료되어야 US1~US3 구현 가능

### TDD — TypoEvent

- [X] T004 [P] `tests/unit/test_typo_event.py` 작성 — `typed_command` 비어 있으면 ValueError, `occurred_at` 자동 설정, 불변(frozen) 검증 (Red: 테스트 실패 확인)
- [X] T005 `tease_typo/domain/typo_event.py` 구현 — `@dataclass(frozen=True)` 기반 `TypoEvent` 클래스, Google Style docstring 포함 (T004 통과)

### TDD — Effect ABC

- [X] T006 [P] `tests/unit/test_effect_abc.py` 작성 — 구체 스텁 클래스로 ABC 계약 검증: `name`/`description`/`render()` 미구현 시 `TypeError`, 구현 시 정상 인스턴스화 확인 (Red)
- [X] T007 [P] `tease_typo/domain/effect.py` 구현 — `Effect(ABC)` 추상 기반 클래스, `name`, `description` 추상 프로퍼티, `render(typo_event: TypoEvent)` 추상 메서드, Google Style docstring 포함 (T006 통과)

### TDD — EffectLibrary

- [X] T008 [P] `tests/unit/test_effect_library.py` 작성 — `register()` 후 `count` 증가, `select_random()` Effect 반환, 비어 있을 때 폴백 Effect 반환, `list_all()` `list[tuple[str, str]]` 반환 검증 (Red)
- [X] T009 `tease_typo/domain/effect_library.py` 구현 — `EffectLibrary` 클래스 (`register`, `select_random`, `list_all`, `count`), 빈 라이브러리 폴백 처리, Google Style docstring 포함 (T008 통과)

**Checkpoint**: `pytest tests/unit/test_typo_event.py tests/unit/test_effect_library.py tests/unit/test_effect_abc.py` 전부 통과

---

## Phase 3: User Story 1 — 오타 발생 시 웃긴 효과 표시 (Priority: P1) 🎯 MVP

**Goal**: 잘못된 명령어 입력 시 "command not found" 대신 웃긴 효과가 출력된다.

**Independent Test**: `asdfgh` 입력 → rich Panel 기반 조롱 메시지 출력 + exit code 127

### TDD — Tests for User Story 1 (먼저 작성, 반드시 실패 확인)

- [X] T010 [P] [US1] `tests/unit/test_mocking_text_effect.py` 작성 — `name`/`description` 프로퍼티 반환, `render()` 호출 시 예외 없음, `Effect` ABC 서브클래스 확인 (Red)
- [X] T011 [P] [US1] `tests/unit/test_command_handler.py` 작성 — `typed_command` 인자로 `main()` 호출 시 exit 127, `--list` 호출 시 exit 0, **빈 EffectLibrary로 `main()` 호출 시 폴백 메시지 출력 후 exit 127(FR-005)** 검증 (Red)
- [X] T012 [P] [US1] `tests/integration/test_typo_handler_flow.py` 작성 — CLI → EffectLibrary → MockingTextEffect.render() 전체 흐름, exit 127 확인, **`render()`가 예외를 던질 때 graceful exit 127(FR-005)**, **유효한 명령어는 이 모듈이 호출되지 않음을 구조적으로 검증(FR-004)** (Red)

### Implementation for User Story 1

- [X] T013 [US1] `tease_typo/effects/mocking_text_effect.py` 구현 — `MockingTextEffect(Effect)`, rich `Panel`으로 조롱 메시지 10개 중 랜덤 출력, Google Style docstring (T010 통과)
- [X] T014 [US1] `tease_typo/cli/command_handler.py` 구현 — `click` 기반 `main()`, `typed_command` 인자 처리, `EffectLibrary` 초기화 및 `MockingTextEffect` 등록, `effect.render(typo_event)` 호출 후 `sys.exit(127)`, render() 예외 시 graceful 처리 (T011, T012 통과)
- [X] T015 [US1] `tease_typo/__main__.py` 구현 — `from tease_typo.cli.command_handler import main; main()` 진입점
- [X] T016 [P] [US1] `tests/unit/test_install_handler.py` 작성 — bash RC 파일 삽입/제거 로직 단위 검증, zsh RC 파일 삽입/제거 로직 단위 검증, 쉘 자동 감지 로직 검증 (Red)
- [X] T017 [US1] `tease_typo/cli/install_handler.py` 구현 및 `command_handler.py`에 `install`/`uninstall` 서브커맨드 연결 — RC 파일 삽입·제거 로직을 `install_handler.py`에 독립 함수로 분리, bash/zsh 자동 감지 (T016 통과)

**Checkpoint**: `pip install -e .` → `tease-typo install` → 새 터미널에서 `asdfgh` 입력 → 효과 출력 확인

---

## Phase 4: User Story 2 — 랜덤 효과 선택 (Priority: P2)

**Goal**: 잘못된 명령어를 반복 입력할 때 매번 다른 랜덤 효과가 표시된다.

**Independent Test**: `asdfgh` 10회 입력 시 최소 3종류 이상 서로 다른 효과 출력 확인

### TDD — Tests for User Story 2 (먼저 작성, 반드시 실패 확인)

- [X] T018 [P] [US2] `tests/unit/test_ascii_art_effect.py` 작성 — `Effect` 서브클래스, `render()` 예외 없음, ASCII 아트 출력 확인 (Red)
- [X] T019 [P] [US2] `tests/unit/test_emoji_effect.py` 작성 (Red)
- [X] T020 [P] [US2] `tests/unit/test_fake_progress_effect.py` 작성 (Red)
- [X] T021 [P] [US2] `tests/unit/test_rage_meter_effect.py` 작성 (Red)
- [X] T022 [P] [US2] `tests/unit/test_wall_of_shame_effect.py` 작성 (Red)
- [X] T023 [P] [US2] `tests/unit/test_fake_dictionary_effect.py` 작성 (Red)
- [X] T024 [P] [US2] `tests/unit/test_scoreboard_effect.py` 작성 (Red)
- [X] T025 [P] [US2] `tests/unit/test_countdown_effect.py` 작성 (Red)
- [X] T026 [P] [US2] `tests/unit/test_typing_shame_effect.py` 작성 (Red)
- [X] T027 [P] [US2] `tests/unit/test_effect_library.py`에 랜덤성 테스트 추가 — 10개 효과 등록 후 10회 호출 시 최소 3종류 이상 다른 효과 반환 검증 (Red)

### Implementation for User Story 2

- [X] T028 [P] [US2] `tease_typo/effects/ascii_art_effect.py` 구현 — `AsciiArtEffect`, pyfiglet으로 "NOOB"/"오타왕" 등 랜덤 텍스트 ASCII 아트 생성, rich Console 스타일링 (T018 통과)
- [X] T029 [P] [US2] `tease_typo/effects/emoji_effect.py` 구현 — `EmojiEffect`, rich Console로 😂🤣💀🤡 이모지 폭탄 출력 (T019 통과)
- [X] T030 [P] [US2] `tease_typo/effects/fake_progress_effect.py` 구현 — `FakeProgressEffect`, rich `Progress`로 "오타 분석 중..." 가짜 진행 바 (T020 통과)
- [X] T031 [P] [US2] `tease_typo/effects/rage_meter_effect.py` 구현 — `RageMeterEffect`, rich `Progress`+`Live`로 분노 게이지 FULL 애니메이션 (T021 통과)
- [X] T032 [P] [US2] `tease_typo/effects/wall_of_shame_effect.py` 구현 — `WallOfShameEffect`, rich `Panel`으로 오타 명령어를 빨간 대형 패널로 강조 (T022 통과)
- [X] T033 [P] [US2] `tease_typo/effects/fake_dictionary_effect.py` 구현 — `FakeDictionaryEffect`, rich `Panel`+`Table`로 오타의 가짜 사전 검색 결과 표시 (T023 통과)
- [X] T034 [P] [US2] `tease_typo/effects/scoreboard_effect.py` 구현 — `ScoreboardEffect`, rich `Table`로 "이 세션 오타 횟수: 999위" 가짜 스코어보드 (T024 통과)
- [X] T035 [P] [US2] `tease_typo/effects/countdown_effect.py` 구현 — `CountdownEffect`, rich `Live`+`Console`로 "10초 안에..." 카운트다운 애니메이션 (T025 통과)
- [X] T036 [P] [US2] `tease_typo/effects/typing_shame_effect.py` 구현 — `TypingShameEffect`, rich `Console`+`Rule`로 "감지됨 → 분석됨 → 창피함" 단계별 텍스트 (T026 통과)
- [X] T037 [US2] `tease_typo/cli/command_handler.py` 업데이트 — `EffectLibrary` 초기화 시 9개 효과 추가 등록 (총 10개), T027 통과 확인

**Checkpoint**: `asdfgh` 10회 입력 시 최소 3종류 이상 서로 다른 효과 출력 확인

---

## Phase 5: User Story 3 — 효과 라이브러리 조회 (Priority: P3)

**Goal**: `tease-typo --list` 실행 시 등록된 모든 효과의 이름과 설명이 출력된다.

**Independent Test**: `tease-typo --list` → 10개 효과 이름·설명 목록 출력 + exit 0

**Note**: `list_all()` 메서드는 Phase 2(T008/T009)에서 이미 구현됨. 이 phase는 CLI `--list` 플래그 연결만 담당한다.

### TDD — Tests for User Story 3 (먼저 작성, 반드시 실패 확인)

- [X] T038 [P] [US3] `tests/unit/test_command_handler.py`에 `--list` 출력 내용 테스트 추가 — 10개 효과 등록 후 `--list` 호출 시 각 효과의 `name`과 `description`이 출력에 포함되는지 검증 (Red)

### Implementation for User Story 3

- [X] T039 [US3] `tease_typo/cli/command_handler.py` 업데이트 — `--list` 플래그 처리, `library.list_all()`로 효과 목록 출력 후 `sys.exit(0)` (T038 통과)

**Checkpoint**: `tease-typo --list` → 10개 효과 목록 출력, exit 0

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: 코드 품질, 커버리지, 문서 최종 검증

- [X] T040 [P] `pyproject.toml`에 `[tool.ruff]`, `[tool.mypy]` 설정 추가 — Python 3.10 타겟, strict 옵션
- [X] T041 [P] `ruff check .` 실행 후 모든 린트 오류 수정
- [X] T042 [P] `mypy tease_typo/` 실행 후 타입 오류 수정
- [X] T043 `pytest --cov=tease_typo --cov-report=term-missing` 실행 — 라인 커버리지 80% 이상 달성 확인
- [X] T044 `quickstart.md` 시나리오 전체 수동 검증 — 설치 → 오타 입력 → 효과 확인(SC-001: 1초 이내 측정 `time tease-typo asdfgh`) → 유효한 명령어 정상 동작 확인(SC-003) → `--list` → 제거

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 의존성 없음 — 즉시 시작 가능
- **Foundational (Phase 2)**: Phase 1 완료 후 시작 — **모든 유저 스토리를 블로킹**
- **US1 (Phase 3)**: Foundational 완료 후 시작
- **US2 (Phase 4)**: US1 완료 후 시작 (EffectLibrary 등록 확장)
- **US3 (Phase 5)**: Foundational 완료 후 시작 (US1과 병렬 가능, `--list` CLI만 추가)
- **Polish (Phase N)**: 원하는 유저 스토리 모두 완료 후

### Within Each User Story

- 테스트 작성 → 실패(Red) 확인 → 구현 → 통과(Green) → 리팩터링

### Parallel Opportunities (US2 — 병렬 최대 활용)

T018~T027 (테스트 10개) 동시 작성, T028~T036 (구현 9개) 동시 구현 가능:

```bash
# 테스트 병렬 작성 (T018~T027)
tests/unit/test_ascii_art_effect.py
tests/unit/test_emoji_effect.py
tests/unit/test_fake_progress_effect.py
...

# 구현 병렬 작업 (T028~T036)
tease_typo/effects/ascii_art_effect.py
tease_typo/effects/emoji_effect.py
tease_typo/effects/fake_progress_effect.py
...
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Phase 1: Setup 완료
2. Phase 2: Foundational 완료 (⚠️ 블로킹)
3. Phase 3: US1 완료
4. **STOP & VALIDATE**: `asdfgh` 입력 → 효과 출력 확인
5. 필요 시 데모/배포

### Incremental Delivery

1. Setup + Foundational → 기반 완료
2. US1 → 1개 효과로 동작 검증 (MVP!)
3. US2 → 9개 효과 추가, 랜덤성 검증
4. US3 → `--list` 기능 추가
5. Polish → 품질 기준 통과

---

## Summary

| 항목 | 수 |
|------|----|
| 전체 태스크 | 44개 |
| Phase 1 (Setup) | 3개 |
| Phase 2 (Foundational) | 6개 |
| Phase 3 (US1, P1) | 8개 (테스트 3 + 구현 5) |
| Phase 4 (US2, P2) | 20개 (테스트 10 + 구현 10) |
| Phase 5 (US3, P3) | 2개 (테스트 1 + 구현 1) |
| Phase N (Polish) | 5개 |
| 병렬 가능 태스크 | 31개 |
