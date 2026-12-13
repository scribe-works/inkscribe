---
name: inkscribe
description: Standardized theme-based CLI output library built on rich with automatic quoted-variable highlighting and output muting.
---

# Inkscribe Agent Protocol

## Invariants
1. **No Manual BBCode:** Never pass Rich BBCode tags (`[bold]...[/bold]`) inside `ui.*` strings. Quoted substrings (`'var'`, `"var"`) are highlighted automatically by `VariableHighlighter`.
2. **Centralized Output:** Route all CLI messages through `from inkscribe import ui` instead of raw `print()`.

## Python API
- **Init / Singleton:**
  - `from inkscribe import ui` (default instance)
  - `from inkscribe import init_ui` -> `ui = init_ui(custom_theme_config=...)` (call before first use if customizing themes)
- **Messages:** `ui.success(msg)`, `ui.error(msg)`, `ui.warning(msg)`, `ui.info(msg)`, `ui.title(msg)`, `ui.code(code_str, language="bash")`
- **Muting:** `ui.mute(*themes)` / `ui.unmute(*themes)` (no args = all), or `with ui.muted(*themes):`
- **Factories & Render:** `ui.create_table(*headers)`, `ui.create_panel(renderable)`, `ui.create_syntax(code, lexer)`, `ui.create_progress()`, `ui.render(renderable)`