# Tease-Typo

[한국어](README.md) | English

A CLI tool that roasts you with funny effects whenever you mistype a command — because `command not found` is too polite.

```
$ gti
╭─────────────────────────────────────────╮
│  🤣 Really? 'gti'? Bold move.           │
╰─────────────────────────────────────────╯
```

> Built for people who type `gti` at least three times a day.

---

## Install

```bash
pipx install tease-typo
```

> No `pipx`? `brew install pipx` or `pip install pipx`

---

## Shell Integration

Run once after installing:

```bash
tease-typo install
source ~/.zshrc   # or source ~/.bashrc
```

Every typo from now on will be met with the mockery it deserves.

---

## Usage

```bash
# Enable shell integration
tease-typo install

# Disable shell integration
tease-typo uninstall

# List all effects
tease-typo --list

# Specify a shell explicitly (default: auto-detected)
tease-typo install --shell zsh
tease-typo install --shell bash
```

---

## Effects (10 total)

| Effect | Description |
|--------|-------------|
| `mocking_text` | A panel of mocking messages |
| `ascii_art` | Your typo in giant ASCII art |
| `emoji` | Emoji bomb |
| `fake_progress` | Fake "Analyzing typo..." progress bar |
| `rage_meter` | Rage gauge filling to MAX |
| `wall_of_shame` | Your typo on a giant red panel |
| `fake_dictionary` | Fake dictionary entry for your typo |
| `scoreboard` | Fake all-time typo leaderboard |
| `countdown` | Suspenseful countdown with a twist |
| `typing_shame` | Detected → Analyzed → Registered → Shamed |

---

## Adding Custom Effects (OCP)

You can add effects without touching any existing code.

**1. Create a new file** `tease_typo/effects/my_effect.py`:

```python
from tease_typo.domain.effect import Effect
from tease_typo.domain.typo_event import TypoEvent

class MyEffect(Effect):
    @property
    def name(self) -> str:
        return "my_effect"

    @property
    def description(self) -> str:
        return "My custom effect"

    def render(self, typo_event: TypoEvent) -> None:
        print(f"'{typo_event.typed_command}'? Seriously?")
```

**2. Register it** in `tease_typo/cli/command_handler.py`:

```python
from tease_typo.effects.my_effect import MyEffect

def _build_default_library() -> EffectLibrary:
    library = EffectLibrary()
    ...
    library.register(MyEffect())  # add this line
    return library
```

---

## Development

```bash
git clone https://github.com/imscow11253/tease-typo
cd tease-typo

python3 -m venv .venv
source .venv/bin/activate

pip install -e ".[dev]"

pytest                                           # run tests
pytest --cov=tease_typo --cov-report=term-missing  # coverage
ruff check .                                     # lint
mypy tease_typo/                                # type check
```

---

## Requirements

- Python 3.9+
- bash or zsh (macOS / Linux)

---

## P.S.

This project was built using [spec-kit](https://github.com/github/spec-kit).

---

## License

MIT
