# CLI Contract: tease-typo

**Tool**: TeaseTypo | **Version**: 1.0.0 | **Date**: 2026-05-07

---

## 개요

`tease-typo`는 쉘의 `command_not_found` 핸들러에 의해 자동 호출되거나
사용자가 직접 실행할 수 있는 CLI 도구이다.

---

## 명령어 인터페이스

### 1. 오타 효과 출력 (핵심 기능)

쉘 핸들러에 의해 자동 호출됨.

```
tease-typo <typed_command>
```

| 항목 | 내용 |
|------|------|
| 인자 | `typed_command` — 사용자가 입력한 잘못된 명령어 문자열 |
| 출력 | stdout: 랜덤 효과 (ASCII 아트, 텍스트 패널 등) |
| 오류 출력 | stderr: 내부 오류 발생 시 최소 오류 메시지 (스택 트레이스 미노출) |
| 종료 코드 | `127` — 표준 command not found exit code |

**예시**:
```bash
$ tease-typo gti
# → 랜덤 효과 출력 (예: ASCII 아트 "NOOB")
# exit code: 127
```

---

### 2. 효과 목록 조회

```
tease-typo --list
```

| 항목 | 내용 |
|------|------|
| 인자 | 없음 |
| 출력 | stdout: 등록된 효과 목록 (이름, 설명) |
| 종료 코드 | `0` |

**출력 형식**:
```
Available effects (10):
  mocking_text       — 조롱 텍스트 메시지를 패널로 표시
  ascii_art          — "NOOB" / "오타왕" ASCII 아트 출력
  emoji_burst        — 😂🤣💀🤡 이모지 폭탄
  fake_progress      — 가짜 "오타 분석 중" 진행 바
  rage_meter         — 분노 게이지 FULL 애니메이션
  wall_of_shame      — 오타 명령어 빨간 대형 패널 강조
  fake_dictionary    — 가짜 사전 검색 결과 표시
  scoreboard         — 가짜 오타 스코어보드
  countdown          — "10초 안에..." 카운트다운
  typing_shame       — 단계별 창피 텍스트 애니메이션
```

---

### 3. 쉘 통합 설치

```
tease-typo install [--shell bash|zsh]
```

| 항목 | 내용 |
|------|------|
| 옵션 | `--shell` — 대상 쉘 (미지정 시 현재 쉘 자동 감지) |
| 동작 | `~/.bashrc` 또는 `~/.zshrc`에 핸들러 함수 삽입 |
| 출력 | stdout: 설치 성공 메시지 및 적용 방법 안내 |
| 종료 코드 | `0` (성공), `1` (오류) |

**쉘 핸들러 삽입 내용**:

bash (`~/.bashrc`에 추가):
```bash
# TeaseTypo — command not found handler
command_not_found_handle() {
    tease-typo "$1"
    return 127
}
export -f command_not_found_handle
```

zsh (`~/.zshrc`에 추가):
```zsh
# TeaseTypo — command not found handler
command_not_found_handler() {
    tease-typo "$1"
    return 127
}
```

---

### 4. 쉘 통합 제거

```
tease-typo uninstall [--shell bash|zsh]
```

| 항목 | 내용 |
|------|------|
| 동작 | rc 파일에서 TeaseTypo 핸들러 블록 제거 |
| 종료 코드 | `0` (성공), `1` (오류) |

---

## 전역 옵션

| 옵션 | 설명 |
|------|------|
| `--help`, `-h` | 도움말 출력 |
| `--version` | 버전 출력 |

---

## 종료 코드 정의

| 코드 | 의미 |
|------|------|
| `0` | 정상 종료 |
| `1` | 내부 오류 |
| `127` | command not found (오타 효과 출력 후 반환) |

---

## 오류 처리 원칙

- 효과 렌더링 중 오류 발생 시 스택 트레이스를 노출하지 않는다.
- 대신 간단한 폴백 메시지("너 또 틀렸어!")를 출력하고 exit 127로 종료한다.
- 터미널 세션을 절대 중단시키지 않는다.
