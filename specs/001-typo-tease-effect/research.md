# Research: TeaseTypo — 터미널 오타 놀리기 시스템

**Branch**: `001-typo-tease-effect` | **Date**: 2026-05-07

---

## 1. Shell 통합 — command_not_found 핸들러

**Decision**: bash와 zsh 모두 지원하는 설치 스크립트를 제공한다.

| 쉘 | 함수명 | 등록 위치 | export 필요 |
|----|--------|-----------|------------|
| bash | `command_not_found_handle` | `~/.bashrc` | `export -f command_not_found_handle` 필요 |
| zsh | `command_not_found_handler` | `~/.zshrc` | 불필요 (zsh이 자동 탐색) |

함수 시그니처:
```bash
# bash
command_not_found_handle() {
    tease-typo "$1"
    return 127
}
export -f command_not_found_handle

# zsh
command_not_found_handler() {
    tease-typo "$1"
    return 127
}
```

**Rationale**: 두 쉘의 핸들러 이름이 다르기 때문에 설치 스크립트에서 현재 쉘을 감지하여
적절한 함수를 rc 파일에 삽입한다. exit code 127은 command not found의 표준 코드이다.

**Alternatives considered**: fish shell 지원 — MVP 범위 밖으로 제외.

---

## 2. Python 터미널 라이브러리

**Decision**: `rich`를 주 렌더링 라이브러리로, `pyfiglet`을 ASCII 아트 생성에 사용한다.

### rich

| 기능 | 사용 방법 | TeaseTypo 활용 |
|------|-----------|---------------|
| `Panel` | 테두리 있는 박스 | 효과 전체를 패널로 감싸 강조 |
| `Console.print()` | ANSI 색상/스타일 텍스트 | 조롱 메시지 스타일링 |
| `Progress` | 애니메이션 진행 바 | 가짜 "오타 분석 중" 진행 바 |
| `Spinner` | 회전 인디케이터 | 가짜 처리 중 애니메이션 |
| `Live` | 실시간 업데이트 | 실시간 rage meter 표시 |
| `Rule` | 수평선 | 효과 구분선 |
| `Table` | 표 | 가짜 스코어보드 |

### pyfiglet

- 500+ 내장 폰트 (slant, banner, big, small 등)
- 사용법: `pyfiglet.Figlet(font='slant').renderText('오타왕')`
- 반환값은 문자열 → rich Console로 스타일링 가능

**Rationale**: `rich`는 Python 터미널 UI의 사실상 표준이며, 화려한 효과를 최소 코드로
구현할 수 있다. `pyfiglet`은 ASCII 아트 텍스트 생성에 가장 검증된 라이브러리이다.

**Alternatives considered**: `blessed` (low-level, 코드량 많음), `art` (고정 아트만 제공, 동적 텍스트 불가) — 제외.

---

## 3. OCP 기반 Effect 아키텍처

**Decision**: Python ABC(Abstract Base Class)를 활용한 전략 패턴으로 설계한다.

```
Effect (ABC)
├── render(typo_event: TypoEvent) -> None  [abstractmethod]
├── name: str                              [abstractmethod property]
└── description: str                       [abstractmethod property]

구체 Effect 클래스들:
├── MockingTextEffect     — 조롱 텍스트 메시지 (rich Panel)
├── AsciiArtEffect        — pyfiglet ASCII 아트 (rich Console)
├── EmojiEffect           — 이모지 폭탄 (rich Console)
├── FakeProgressEffect    — 가짜 진행 바 (rich Progress)
├── RageMeterEffect       — 분노 게이지 (rich Progress + Live)
├── WallOfShameEffect     — 오타 강조 패널 (rich Panel)
├── FakeDictionaryEffect  — 가짜 사전 검색 (rich Panel + Table)
├── ScoreboardEffect      — 가짜 스코어보드 (rich Table)
├── CountdownEffect       — 카운트다운 (rich Live)
└── TypingShameEffect     — 단계별 창피 메시지 (rich Console)
```

**Rationale**: 새로운 효과 유형(이미지, 사운드)을 추가할 때 `Effect`를 상속하는 클래스만
새로 만들면 되고, `EffectLibrary`나 `TypoHandler`를 전혀 수정하지 않아도 된다 (OCP 달성).

---

## 4. 패키징 및 배포

**Decision**: `pyproject.toml` 기반 패키징, CLI 진입점 `tease-typo`로 등록.

```toml
[project.scripts]
tease-typo = "tease_typo.cli.command_handler:main"
```

설치: `pip install -e .` (개발), `pip install .` (일반)
쉘 훅 등록: 설치 후 `tease-typo install` 명령으로 rc 파일 자동 설정.

---

## 5. 테스트 전략

**Decision**: `pytest` + `pytest-cov`로 단위/통합 테스트를 분리한다.

```bash
pytest                              # 전체 테스트
pytest --cov=tease_typo --cov-report=term-missing  # 커버리지 포함
pytest tests/unit/                  # 단위 테스트만
pytest tests/integration/           # 통합 테스트만
```

TDD 사이클: 각 Effect 클래스마다 테스트 먼저 작성 → 실패 확인 → 구현 → 통과 확인 → 리팩터링.

---

## 6. 기본 제공 효과 목록 (10개)

| # | 클래스 | 효과 설명 |
|---|--------|-----------|
| 1 | `MockingTextEffect` | "또 틀렸어? 진짜?" rich 패널 |
| 2 | `AsciiArtEffect` | "NOOB" / "오타왕" ASCII 아트 |
| 3 | `EmojiEffect` | 😂🤣💀🤡 이모지 폭탄 |
| 4 | `FakeProgressEffect` | "오타 분석 중... 100%" 가짜 진행 바 |
| 5 | `RageMeterEffect` | 분노 게이지 FULL 애니메이션 |
| 6 | `WallOfShameEffect` | 오타 명령어를 빨간 패널로 크게 강조 |
| 7 | `FakeDictionaryEffect` | 오타를 가짜 사전에서 찾아주는 효과 |
| 8 | `ScoreboardEffect` | "이 세션 오타 횟수: 999위" 가짜 스코어보드 |
| 9 | `CountdownEffect` | "10초 안에 올바른 명령어 입력 안 하면..." 카운트다운 |
| 10 | `TypingShameEffect` | 단계별 창피 텍스트 ("감지됨 → 분석됨 → 창피함") |
