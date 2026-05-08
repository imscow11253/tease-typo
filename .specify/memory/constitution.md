<!--
SYNC IMPACT REPORT
==================
Version change: 1.0.0 → 2.0.0
Modified principles:
  - II. Java 언어 사용 → II. Python 언어 사용 (언어 교체 — MAJOR 사유)

Added sections: None
Removed sections: None

Templates requiring updates:
  ✅ .specify/templates/plan-template.md — Language/Version 필드를 Python으로 지정 예정 (plan 단계에서 처리)
  ✅ .specify/templates/spec-template.md — 기술 중립적 구조 유지, 변경 불필요
  ✅ .specify/templates/tasks-template.md — 경로 컨벤션(src/, tests/)은 Python에도 동일하게 적용 가능

Follow-up TODOs: None — all placeholders resolved.
-->

# teaseTypo Constitution

## Core Principles

### I. 테스트 주도 개발 (TDD) — NON-NEGOTIABLE

모든 구현은 테스트를 먼저 작성하는 방식으로 진행한다.
Red-Green-Refactor 사이클을 엄격하게 준수한다.

- 테스트 코드가 존재하고, 실패(Red)하는 것을 확인한 뒤에만 구현 코드를 작성한다.
- 구현은 테스트를 통과(Green)시키는 최소한의 코드만 작성한다.
- 통과 이후 코드를 리팩터링(Refactor)하여 설계 품질을 높인다.
- 단위 테스트, 통합 테스트를 구분하여 작성하며, 각 레이어를 독립적으로 검증한다.
- 테스트 없이 작성된 구현 코드는 헌법 위반으로 간주하며 PR 승인이 불가하다.

**Rationale**: 테스트를 먼저 작성하면 요구사항을 명확히 이해한 뒤 구현하게 되어 버그가 줄고,
회귀 방지 안전망이 항상 존재하게 된다.

### II. Python 언어 사용

이 프로젝트의 구현 언어는 Python이다.

- Python 3.10 이상을 사용하며, 버전은 `pyproject.toml` 또는 `.python-version`에 명시한다.
- PEP 8 코딩 스타일을 준수하며, `ruff` 또는 `flake8`로 자동 검사한다.
- 패키지 관리는 `pip` + `pyproject.toml`(또는 `poetry`)을 일관되게 사용하며 버전 관리한다.
- 타입 힌트(Type Hints)를 적극 활용하여 코드의 명확성과 IDE 지원을 높인다.
- 제3자 라이브러리 도입 시 의존성 추가 이유를 PR 설명에 명시한다.

**Rationale**: Python은 터미널 도구 개발에 최적화된 생태계(rich, pyfiglet 등)를 갖추고 있으며,
빠른 기동 시간과 단순한 배포 구조로 이 프로젝트에 가장 적합하다.

### III. 객체지향 설계

Python의 객체지향 원칙을 충실하게 따른다.

- 캡슐화(Encapsulation): 내부 상태를 외부에 직접 노출하지 않고 메서드·프로퍼티를 통해 접근한다.
- 상속(Inheritance): 공통 행위를 적절히 추상화하되, 깊은 상속 계층은 피한다(최대 2–3단계).
- 다형성(Polymorphism): ABC(`abc.ABC`, `abc.abstractmethod`)와 Protocol을 활용하여
  변경에 유연한 설계를 한다.
- 추상화(Abstraction): 도메인 개념을 클래스·ABC·Protocol로 명확히 표현한다.
- SOLID 원칙을 준수한다. 단일 책임(SRP), 개방-폐쇄(OCP), 리스코프 치환(LSP),
  인터페이스 분리(ISP), 의존성 역전(DIP).
- 설계 복잡도가 필요 이상으로 증가하면 반드시 정당화 근거를 문서화한다.

**Rationale**: OOP 원칙 준수는 변경과 확장에 강한 소프트웨어 구조를 만든다.
특히 OCP는 새로운 효과 유형 추가 시 핵심 원칙이다.

### IV. 주석과 클린 코드

주석은 적극적으로 사용하며, 주석을 제외한 코드는 클린 코드 원칙을 따른다.

- **주석 작성 기준**:
  - 클래스와 public 메서드에는 반드시 docstring을 작성한다(Google Style 또는 NumPy Style).
  - 비즈니스 규칙, 알고리즘의 의도, 외부 의존성의 제약처럼 코드만으로 전달하기 어려운
    *왜(Why)* 를 설명하는 인라인 주석을 적극적으로 작성한다.
  - 코드가 무엇을 하는지(What)를 그대로 반복하는 주석은 작성하지 않는다.
- **클린 코드 기준**:
  - 함수는 하나의 역할만 수행한다(단일 책임).
  - 함수의 길이는 20줄 이내를 지향하며, 초과 시 분리를 검토한다.
  - 매직 넘버·매직 문자열은 상수 또는 Enum으로 추출하여 의미를 부여한다.
  - 중복 코드는 공통 함수 또는 유틸리티 모듈로 추출한다.

**Rationale**: docstring은 의도를 설명하고, 클린 코드는 구조를 명확히 하여 유지보수성을 높인다.

### V. 자기 설명적 네이밍

변수명과 함수명은 그 자체로 어떤 작업을 하는지 한눈에 알아볼 수 있도록 작성한다.

- 이름만 읽어도 목적과 동작을 이해할 수 있어야 한다.
- 축약어 사용을 지양한다(예: `usr` → `user`, `cnt` → `count`).
- 불리언 변수/함수는 `is_`, `has_`, `can_` 등 의문형 접두사를 붙인다(예: `is_valid`, `has_permission`).
- 함수명은 동사로 시작하고 행위를 명확히 표현한다(예: `calculate_total_price`, `send_welcome_email`).
- 클래스명은 PascalCase로 표현하며 도메인 개념을 반영한다.
- 단일 문자 변수는 루프 인덱스(`i`, `j`)와 같이 관례가 명확한 경우에만 허용한다.

**Rationale**: 자기 설명적 이름은 코드를 주석 없이도 이해 가능하게 하여 리뷰·온보딩 비용을 낮춘다.

## 개발 워크플로우

모든 기능 개발은 아래 절차를 따른다.

1. 요구사항을 스펙으로 문서화한다(`/speckit-specify`).
2. 구현 전 테스트 코드를 작성하고, 테스트가 실패하는 것을 확인한다.
3. 테스트를 통과하는 최소 구현을 작성한다.
4. 리팩터링하여 코드 품질을 높인다.
5. PR 생성 전 Constitution Check를 통과했는지 검토한다.
6. 코드 리뷰 후 머지한다.

빌드 및 테스트 명령:
- 테스트 실행: `pytest`
- 린트 검사: `ruff check .` 또는 `flake8`
- 타입 검사: `mypy src/`
- 의존성 설치: `pip install -e ".[dev]"`

## 품질 기준

PR 승인 요건:

- 모든 테스트가 통과해야 한다.
- 새로운 기능에는 반드시 테스트가 포함되어야 한다(TDD 원칙).
- 테스트 커버리지 목표: 라인 커버리지 80% 이상(`pytest-cov`로 측정).
- 모든 public 클래스·함수에 docstring이 작성되어 있어야 한다.
- 네이밍 원칙(Principle V)을 준수해야 한다(snake_case 함수·변수, PascalCase 클래스).
- SOLID 원칙 위반이 없거나, 위반 시 정당화 근거가 문서화되어 있어야 한다.
- `ruff` 또는 `flake8` 검사에서 오류가 없어야 한다.

## Governance

이 헌법은 프로젝트의 모든 개발 관행보다 우선한다.
헌법 개정은 아래 절차를 거쳐야 한다.

1. 개정 사유와 변경 내용을 문서화하여 PR로 제출한다.
2. 팀원 과반수의 승인을 받는다.
3. 개정 후 모든 영향을 받는 템플릿과 문서를 업데이트한다.
4. `/speckit-constitution` 명령으로 헌법을 갱신하고 `CONSTITUTION_VERSION`을 올린다.

버전 정책:
- **MAJOR**: 기존 원칙의 제거 또는 근본적인 재정의.
- **MINOR**: 새로운 원칙·섹션 추가 또는 실질적인 내용 확장.
- **PATCH**: 표현 개선, 오타 수정, 비의미적 수정.

모든 PR 리뷰 시 이 헌법 준수 여부를 확인하며, 위반 사항은 승인 전에 해결해야 한다.

**Version**: 2.0.0 | **Ratified**: 2026-05-07 | **Last Amended**: 2026-05-07
