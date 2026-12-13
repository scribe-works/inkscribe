# Inkscribe

A lightweight, theme-based UI toolkit for Python CLI applications built on top of `rich`.

## Key Features
- **Semantic Themes:** `ui.success()`, `ui.error()`, `ui.warning()`, `ui.info()`, `ui.title()`, `ui.code()`.
- **Automatic Variable Highlighting:** Quoted values (`'file.py'`, `"value"`) are highlighted automatically without manual BBCode tags.
- **Flexible Muting:** Suppress specific themes or all output via `ui.mute()`, `ui.unmute()`, and `with ui.muted():`.
- **Rich Component Factories:** Consistent defaults for `create_table()`, `create_panel()`, `create_syntax()`, and `create_progress()`.
- **Unicode / ASCII Fallback:** Automatically adapts prefixes for legacy Windows consoles.

## Installation

```bash
pip install inkscribe
```

Or with `uv`:

```bash
uv add inkscribe
```

## Quick Start

```python
from inkscribe import ui

ui.title("Deployment")
ui.info("Reading config from 'config.yml'")
ui.success("Service 'api' started")
ui.warning("Cache 'tmp/' is older than 7 days")

with ui.muted("info"):
    ui.info("This message is suppressed")
```

## License

MIT License. See [LICENSE](LICENSE) for details.