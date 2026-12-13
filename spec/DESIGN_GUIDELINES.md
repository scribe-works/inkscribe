# Inkscribe Design & Development Guidelines

## 1. Core & Scope
- **Root Hygiene:** Keep the repository root clean (`README.md`, `CONTRIBUTING.md`, `LICENSE`, `.gitignore`, `pyproject.toml`). Keep specs in `spec/` and agent contracts in `skills/inkscribe/SKILL.md`.
- **Scope Boundary:** Inkscribe is a lightweight, theme-based CLI output wrapper over `rich`. It must NOT contain domain business logic or application-specific formatting.
- **Zero-Knowledge Public Code:** Never commit secrets, tokens, or hardcoded personal machine paths.
- **Encoding & Language:** All public code, CLI output, and docs must be in English and saved as **UTF-8 without BOM**.

## 2. Architecture & UI Invariants
- **Strict Prohibition of BBCode:** Never use Rich BBCode tags (`[tag]...[/tag]`) in strings passed to `ui.*` methods. Automatic `VariableHighlighter` handles quoted substrings (`'...'`, `"..."`).
- **Centralized Singleton & Muting:** Expose a default `ui` singleton and `init_ui()` factory; support selective/global output suppression via `mute()`, `unmute()`, and `muted()`.

## 3. Testing & Quality
- Every theme, highlighting, muting, and factory helper must have deterministic unit tests in `tests/`.
- Run `uv run pytest`, `uv run ruff check .`, and `uv run mypy src` before every release tag.

## 4. Versioning & PyPI Publishing
- Use atomic **Conventional Commits** (`feat:`, `fix:`, `docs:`, `test:`, `chore:`) and **SemVer** tags (`v0.1.0`).
- **PyPI Trusted Publisher (OIDC):** Never store `PYPI_TOKEN` secrets. Releases are built with `uv build` and published automatically on `v*` tag pushes via `.github/workflows/publish.yml` and the protected `pypi` GitHub Environment.