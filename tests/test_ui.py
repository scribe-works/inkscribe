from io import StringIO

from rich.console import Console
from rich.panel import Panel
from rich.style import Style
from rich.progress import Progress
from rich.syntax import Syntax
from rich.table import Table
from rich.text import Text

from inkscribe import init_ui, ui
from inkscribe.ui import UIManager, VariableHighlighter


def _make_test_ui() -> tuple[UIManager, StringIO]:
    buf = StringIO()
    manager = UIManager()
    manager._console = Console(file=buf, force_terminal=False, no_color=True, width=120)
    return manager, buf


def test_singleton_init_ui():
    assert init_ui() is ui


def test_themed_messages_output():
    manager, buf = _make_test_ui()
    manager.success("Saved 'config.yml'")
    manager.error("Failed 'task'")
    manager.warning("Check 'path'")
    manager.info("Loaded 'items'")
    manager.title("Header")

    out = buf.getvalue()
    assert "Saved 'config.yml'" in out
    assert "Failed 'task'" in out
    assert "Check 'path'" in out
    assert "Loaded 'items'" in out
    assert "Header" in out


def test_mute_unmute_and_context_manager():
    manager, buf = _make_test_ui()

    manager.mute("info")
    manager.info("hidden info")
    manager.warning("visible warning")
    assert "hidden info" not in buf.getvalue()
    assert "visible warning" in buf.getvalue()

    manager.unmute("info")
    manager.info("restored info")
    assert "restored info" in buf.getvalue()

    with manager.muted():
        manager.error("suppressed error")
        manager.render("suppressed render")
    assert "suppressed error" not in buf.getvalue()
    assert "suppressed render" not in buf.getvalue()


def test_variable_highlighter_spans():
    highlighter = VariableHighlighter()
    highlighter.style = Style(color="green")
    text = Text("File 'app.py' in \"src\"")
    highlighter.highlight(text)
    assert len(text.spans) == 2


def test_component_factories():
    manager, _ = _make_test_ui()
    assert isinstance(manager.create_table("Col1", "Col2"), Table)
    assert isinstance(manager.create_panel("Body"), Panel)
    assert isinstance(manager.create_syntax("print(1)", "python"), Syntax)
    assert isinstance(manager.create_progress(), Progress)