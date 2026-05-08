# Data Model: TeaseTypo — 터미널 오타 놀리기 시스템

**Branch**: `001-typo-tease-effect` | **Date**: 2026-05-07

---

## 도메인 엔티티

### TypoEvent

오타 이벤트. 사용자가 잘못된 명령어를 입력했을 때 생성되는 값 객체(Value Object).

| 필드 | 타입 | 설명 | 검증 규칙 |
|------|------|------|-----------|
| `typed_command` | `str` | 사용자가 입력한 잘못된 명령어 | 비어 있으면 안 됨 |
| `occurred_at` | `datetime` | 이벤트 발생 시각 | 생성 시 자동 설정 |

- 불변 객체(immutable). `dataclass(frozen=True)`로 구현.
- `TypoEvent`는 생성 이후 변경되지 않는다.

---

### Effect (ABC)

오타 발생 시 표시되는 효과의 추상 기반 클래스.
모든 구체 효과 클래스는 이 인터페이스를 구현해야 한다.

| 멤버 | 종류 | 설명 |
|------|------|------|
| `name` | `@property` (abstract) | 효과의 고유 이름 (예: "mocking_text") |
| `description` | `@property` (abstract) | 사람이 읽을 수 있는 효과 설명 |
| `render(typo_event)` | abstractmethod | 효과를 터미널에 출력한다 |

**OCP 보장**: 새로운 효과 유형은 `Effect`를 상속하는 클래스를 추가하는 것만으로 구현 가능.
`EffectLibrary`나 `TypoHandler` 코드는 변경하지 않는다.

---

### 구체 Effect 클래스 (10개)

모두 `Effect`를 상속하며 `render(typo_event: TypoEvent)` 메서드를 구현한다.

| 클래스 | 모듈 위치 | 주요 사용 라이브러리 | 효과 설명 |
|--------|-----------|---------------------|-----------|
| `MockingTextEffect` | `effects/mocking_text_effect.py` | rich Panel, Console | 조롱 텍스트 메시지를 패널로 표시 |
| `AsciiArtEffect` | `effects/ascii_art_effect.py` | pyfiglet, rich Console | "NOOB" / "오타왕" ASCII 아트 출력 |
| `EmojiEffect` | `effects/emoji_effect.py` | rich Console | 😂🤣💀🤡 이모지 폭탄 |
| `FakeProgressEffect` | `effects/fake_progress_effect.py` | rich Progress | 가짜 "오타 분석 중" 진행 바 |
| `RageMeterEffect` | `effects/rage_meter_effect.py` | rich Progress, Live | 분노 게이지 FULL 애니메이션 |
| `WallOfShameEffect` | `effects/wall_of_shame_effect.py` | rich Panel | 오타 명령어 빨간 대형 패널 강조 |
| `FakeDictionaryEffect` | `effects/fake_dictionary_effect.py` | rich Panel, Table | 가짜 사전 검색 결과 표시 |
| `ScoreboardEffect` | `effects/scoreboard_effect.py` | rich Table | 가짜 오타 스코어보드 |
| `CountdownEffect` | `effects/countdown_effect.py` | rich Live, Console | "10초 안에..." 카운트다운 |
| `TypingShameEffect` | `effects/typing_shame_effect.py` | rich Console, Rule | 단계별 창피 텍스트 애니메이션 |

---

### EffectLibrary

등록된 모든 `Effect` 인스턴스를 관리하고 랜덤 선택 기능을 제공하는 컬렉션.

| 멤버 | 타입 | 설명 |
|------|------|------|
| `_effects` | `list[Effect]` | 등록된 효과 목록 (내부 상태) |
| `register(effect)` | 메서드 | 효과를 라이브러리에 추가 |
| `select_random()` | 메서드 | 등록된 효과 중 하나를 무작위로 반환 |
| `list_all()` | 메서드 | 등록된 모든 효과의 이름·설명 반환 |
| `count` | `@property` | 등록된 효과 수 |

- `_effects`가 비어 있을 때 `select_random()`은 `EmptyLibraryError`를 발생시키지 않고
  기본 폴백 메시지("너 또 틀렸어!")를 반환하는 `FallbackEffect`를 반환한다.

---

### TypoHandler

오타 이벤트를 받아 효과를 선택하고 렌더링하는 오케스트레이터.

| 멤버 | 타입 | 설명 |
|------|------|------|
| `_library` | `EffectLibrary` | 효과 라이브러리 (의존성 주입) |
| `handle(typo_event)` | 메서드 | 이벤트를 받아 효과 선택 → 렌더링 |

---

## 엔티티 관계

```
TypoEvent ──────────────► TypoHandler
  (value object)              │
                              │ uses
                              ▼
                        EffectLibrary ──── register() ──► Effect (ABC)
                              │                               ▲
                              │ select_random()               │ implements
                              ▼                               │
                         Effect instance          MockingTextEffect
                              │                  AsciiArtEffect
                              │ render(typo_event) EmojiEffect
                              ▼                  FakeProgressEffect
                         Terminal output         RageMeterEffect
                                                 WallOfShameEffect
                                                 FakeDictionaryEffect
                                                 ScoreboardEffect
                                                 CountdownEffect
                                                 TypingShameEffect
```

---

## 상태 전이

`EffectLibrary`의 상태:

```
초기화됨 (비어 있음)
    │ register(effect) × N
    ▼
효과 등록됨 (1개 이상)
    │ select_random() 반복 호출
    ▼
랜덤 선택 가능 상태 (정상 운영)
```

`TypoEvent` 처리 흐름:

```
쉘: command_not_found 발생
    │
    ▼
CLI entry point: main(argv)
    │ TypoEvent 생성
    ▼
TypoHandler.handle(typo_event)
    │ EffectLibrary.select_random()
    │ effect.render(typo_event)
    ▼
터미널에 효과 출력 → 종료 (exit 127)
```
