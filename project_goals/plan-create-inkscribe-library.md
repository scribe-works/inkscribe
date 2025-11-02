## План по созданию библиотеки `InkScribe`

Этот документ описывает пошаговый процесс выделения модуля `ui.py` в отдельную, публичную Python-библиотеку `InkScribe`, управляемую с помощью Poetry.

### Фаза 1: Создание фундамента проекта

На этом этапе мы подготовим структуру проекта, настроим зависимости и инициализируем систему контроля версий.

1.  **Инициализация проекта с помощью Poetry:**
    *   Выполнить команду для создания скелета проекта со `src`-структурой:
        ```bash
        poetry new inkscribe --src
        ```
    *   Перейти в директорию проекта:
        ```bash
        cd inkscribe
        ```

2.  **Инициализация Git-репозитория:**
    *   Создать локальный репозиторий для отслеживания изменений:
        ```bash
        git init
        git add .
        git commit -m "feat: initial project structure from poetry"
        ```

3.  **Настройка `pyproject.toml`:**
    *   Открыть файл `pyproject.toml` и заполнить метаданные проекта в соответствии с нашими договоренностями:

        ```toml
        [project]
        name = "inkscribe"
        version = "0.1.0"
        description = "A powerful, theme-based UI toolkit for beautiful and consistent CLI applications."
        authors = [
          { name="The Scribe Works", email="contact@thescribeworks.dev" } # Заменить на реальный email
        ]
        license = "MIT"
        readme = "README.md"
        repository = "https://github.com/the-scribe-works/inkscribe" # Заменить на реальный URL
        keywords = ["cli", "ui", "terminal", "rich", "theming", "developer-tools"]
        requires-python = ">=3.14" # Как в исходном проекте
        dependencies = [
            "rich (>=14.2.0,<15.0.0)",
        ]

        [tool.poetry.group.dev.dependencies]
        pytest = "^8.0.0" # Добавить pytest для тестирования

        [tool.poetry]
        packages = [{include = "inkscribe", from = "src"}]

        [build-system]
        requires = ["poetry-core>=2.0.0,<3.0.0"]
        build-backend = "poetry.core.masonry.api"
        ```

4.  **Создание структуры директорий и файлов:**
    *   Создать необходимую структуру для документации и тестов:
        ```bash
        # Создание директорий для документации
        mkdir -p docs/en/development
        mkdir -p docs/en/changelogs

        # Создание пустых файлов документации
        touch docs/en/development/architecture.md
        touch docs/en/development/development-rules.md
        touch docs/en/changelogs/index.md

        # Создание директории для тестов
        mkdir tests
        touch tests/test_ui.py
        ```

Ниже представлена визуализация финальной структуры проекта:

```mermaid
graph TD
    A["inkscribe/"] --> B[".git/"];
    A --> C["docs/"];
    C --> C1["en/"];
    C1 --> C2["development/"];
    C2 --> C3["architecture.md"];
    C2 --> C4["development-rules.md"];
    C1 --> C5["changelogs/"];
    C5 --> C6["index.md"];
    A --> D["src/"];
    D --> D1["inkscribe/"];
    D1 --> D2["__init__.py"];
    D1 --> D3["ui.py"];
    A --> E["tests/"];
    E --> E1["test_ui.py"];
    A --> F["pyproject.toml"];
    A --> G["README.md"];
```

### Фаза 2: Реализация основной логики и рефакторинг

На этом этапе мы перенесем существующий код, проведем необходимый рефакторинг для повышения гибкости и добавим новый функционал.

1.  **Перенос кода:**
    *   Скопировать содержимое `ui.py` из `Prompt Scribe` в новый файл `src/inkscribe/ui.py`.
    *   Создать `src/inkscribe/__init__.py`, чтобы сделать `ui` импортируемым. Экспортировать публичный API:
        ```python
        # src/inkscribe/__init__.py
        from .ui import (
            ui,
            success,
            error,
            warning,
            info,
            title,
            code,
            create_table,
            create_panel,
            create_syntax,
            create_progress,
            render,
        )

        __all__ = [
            "ui", "success", "error", "warning", "info", "title", "code",
            "create_table", "create_panel", "create_syntax",
            "create_progress", "render",
        ]
        ```

2.  **Рефакторинг `UIManager` для гибкой конфигурации:**
    *   Изменить конструктор `__init__` класса `UIManager`, чтобы он мог принимать кастомную конфигурацию темы. Если она не передана, используются значения по умолчанию.
        ```python
        # В src/inkscribe/ui.py
        class UIManager:
            def __init__(self, custom_theme_config: Dict | None = None):
                self._console = Console()
                self._supports_unicode = self._check_unicode_support()
                
                default_config = THEME_CONFIG_UNICODE if self._supports_unicode else THEME_CONFIG_ASCII
                
                if custom_theme_config:
                    # Здесь можно будет реализовать логику слияния тем, если понадобится
                    self._theme_config = custom_theme_config
                else:
                    self._theme_config = default_config
        ```

3.  **Реализация режима тишины (`mute`/`unmute`):**
    *   Импортировать `contextmanager` из `contextlib`.
    *   Добавить в `UIManager` состояние `_is_muted`.
    *   Реализовать методы `mute()`, `unmute()` и контекстный менеджер `muted()`.
    *   Обновить методы вывода (`_print_themed`, `render`), чтобы они проверяли флаг `_is_muted`.

        ```python
        # В src/inkscribe/ui.py
        from contextlib import contextmanager

        class UIManager:
            def __init__(self, ...):
                # ...
                self._is_muted = False

            def mute(self):
                self._is_muted = True

            def unmute(self):
                self._is_muted = False

            @contextmanager
            def muted(self):
                """Контекстный менеджер для временного отключения вывода."""
                original_state = self._is_muted
                self._is_muted = True
                try:
                    yield
                finally:
                    self._is_muted = original_state

            def _print_themed(self, ...):
                if self._is_muted:
                    return
                # ... остальная логика метода

            def render(self, ...):
                if self._is_muted:
                    return
                # ... остальная логика метода
        ```
    *   Добавить `muted` в экспорт в `__init__.py`.

4.  **Написание тестов (`tests/test_ui.py`):**
    *   Написать юнит-тесты с использованием `pytest` для проверки:
        *   Корректного вывода для каждой темы (`success`, `error` и т.д.).
        *   Работы автоматического выделения переменных в кавычках.
        *   Правильного переключения между Unicode и ASCII префиксами.
        *   Работы режима тишины: через прямые вызовы `mute()`/`unmute()` и через контекстный менеджер `with ui.muted():`.
        *   Создания сложных компонентов (`Table`, `Panel` и т.д.).

### Фаза 3: Документация и политики проекта

На этом этапе мы создадим документацию, которая важна как для пользователей, так и для будущих контрибьюторов (включая LLM-ассистентов).

1.  **Написание `README.md`:**
    *   Добавить описание проекта, его ключевые особенности, инструкцию по установке (`pip install inkscribe`) и простой пример использования.

2.  **Заполнение `docs/en/changelogs/index.md`:**
    *   Создать первую запись для версии `0.1.0`, следуя стилю и формату `poetry_changelog.txt`.

        ```markdown
        # Change Log

        ## [0.1.0] - YYYY-MM-DD

        ### Added

        - Initial release of `inkscribe`.
        - Core UI manager with theming for success, error, warning, info, and title messages.
        - Automatic variable highlighting for strings in quotes.
        - Factory methods for creating `rich` components like Table, Panel, Syntax, and Progress.
        - Mute mode with `ui.mute()`, `ui.unmute()`, and a `ui.muted()` context manager.
        - Unicode and ASCII fallback for terminal compatibility.
        ```

3.  **Заполнение `docs/en/development/architecture.md`:**
    *   Описать философию, ключевые компоненты (`UIManager`, `VariableHighlighter`) и принципы будущего развития, как это сделано в ваших существующих проектах.

4.  **Заполнение `docs/en/development/development-rules.md`:**
    *   Описать правила коммитов (Conventional Commits), стиля кода, обязательного тестирования и т.д.

### Фаза 4: Публикация и релиз

На этом этапе мы подготовим и выпустим первую версию библиотеки.

1.  **Финальная проверка:**
    *   Убедиться, что все тесты проходят (`poetry run pytest`).
    *   Проверить, что документация актуальна.

2.  **Сборка пакета:**
    *   Выполнить команду для сборки `sdist` и `wheel` пакетов:
        ```bash
        poetry build
        ```

3.  **Публикация (рекомендуется сначала на TestPyPI):**
    *   Настроить репозиторий TestPyPI:
        ```bash
        poetry config repositories.test-pypi https://test.pypi.org/legacy/
        ```
    *   Опубликовать на TestPyPI:
        ```bash
        poetry publish -r test-pypi
        ```
    *   После проверки опубликовать на основном PyPI:
        ```bash
        poetry publish
        ```

4.  **Тегирование в Git:**
    *   Создать тег версии, соответствующий `pyproject.toml`, и отправить его на удаленный репозиторий:
        ```bash
        git tag v0.1.0
        git push origin v0.1.0
        ```
