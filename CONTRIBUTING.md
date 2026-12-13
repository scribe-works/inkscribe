# Contributing to Inkscribe

Thank you for your interest in **Inkscribe**!

## Development Workflow
1. Fork and clone the repository.
2. Read the project standards in [`spec/DESIGN_GUIDELINES.md`](spec/DESIGN_GUIDELINES.md).
3. Install dependencies and run checks with `uv`:
   ```bash
   uv sync
   uv run pytest
   uv run ruff check .
   uv run mypy src
   ```
4. Use [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).