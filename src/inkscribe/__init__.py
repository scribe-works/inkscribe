# src/inkscribe/__init__.py

from typing import Dict, Any
from .ui import UIManager

# Global variable to hold the singleton instance
_ui_instance: UIManager | None = None

def init_ui(custom_theme_config: Dict[str, Any] | None = None) -> UIManager:
    """
    Initializes and returns the singleton UIManager instance.

    On the first call, it creates the instance with the specified theme.
    On subsequent calls, it returns the already created instance, ignoring
    any arguments.

    Args:
        custom_theme_config: An optional dictionary to override the default theme.

    Returns:
        The singleton UIManager instance.
    """
    global _ui_instance
    if _ui_instance is None:
        _ui_instance = UIManager(custom_theme_config=custom_theme_config)
    return _ui_instance

# Get the default instance on import if it hasn't been created yet.
# This provides a default-configured `ui` object for immediate use,
# while still allowing for custom configuration via `init_ui()` before first use.
ui = init_ui()

# Export both the instance and the initialization function
__all__ = ["ui", "init_ui"]