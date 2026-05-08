# QuickStart: TeaseTypo

**Branch**: `001-typo-tease-effect` | **Date**: 2026-05-07

---

## 요구 사항

- Python 3.9 이상
- pip
- bash 또는 zsh 터미널 (macOS / Linux)

---

## 설치

```bash
# 프로젝트 루트에서
pip install -e .
```

개발 의존성(테스트 도구) 포함 설치:
```bash
pip install -e ".[dev]"
```

---

## 쉘 통합 설정

```bash
# 현재 쉘 자동 감지 후 설치
tease-typo install

# 쉘 명시적 지정
tease-typo install --shell bash
tease-typo install --shell zsh
```

설치 후 새 터미널 세션을 열거나 rc 파일을 다시 로드한다:
```bash
source ~/.bashrc   # bash
source ~/.zshrc    # zsh
```

---

## 동작 확인

존재하지 않는 명령어를 입력한다:
```bash
gti
asdfgh
pytohn
```

→ "command not found" 대신 랜덤 효과가 표시된다.

---

## 효과 목록 조회

```bash
tease-typo --list
```

---

## 쉘 통합 제거

```bash
tease-typo uninstall
```

---

## 개발 환경 설정

```bash
# 의존성 설치
pip install -e ".[dev]"

# 테스트 실행
pytest

# 커버리지 포함 테스트
pytest --cov=tease_typo --cov-report=term-missing

# 린트 검사
ruff check .

# 타입 검사
mypy tease_typo/
```

---

## 프로젝트 구조

```
tease_typo/               ← 메인 패키지
├── __init__.py
├── __main__.py           ← python -m tease_typo 진입점
├── domain/
│   ├── effect.py         ← Effect ABC
│   ├── typo_event.py     ← TypoEvent 값 객체
│   └── effect_library.py ← EffectLibrary
├── effects/              ← 구체 효과 클래스 10개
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
    └── command_handler.py ← CLI 진입점 (main 함수)

tests/
├── unit/                 ← 각 클래스 단위 테스트
└── integration/          ← 전체 흐름 통합 테스트

pyproject.toml            ← 패키지 정의 및 의존성
```

---

## 새로운 효과 추가하기 (OCP)

기존 코드를 변경하지 않고 새 효과를 추가할 수 있다:

```python
# tease_typo/effects/my_new_effect.py
from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

class MyNewEffect(Effect):
    @property
    def name(self) -> str:
        return "my_new_effect"

    @property
    def description(self) -> str:
        return "내가 만든 새 효과"

    def render(self, typo_event: TypoEvent) -> None:
        # 원하는 효과 구현
        print(f"'{typo_event.typed_command}'? 정말요?")
```

그리고 `cli/command_handler.py`의 라이브러리 초기화 부분에 등록만 하면 된다:

```python
library.register(MyNewEffect())
```
