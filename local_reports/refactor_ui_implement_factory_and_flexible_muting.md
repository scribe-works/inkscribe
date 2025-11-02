**Changed Files:**
- `src/inkscribe/__init__.py`
- `src/inkscribe/ui.py`

### Summary

This work involved a significant refactoring of the `UIManager` to address critical design flaws that limited its flexibility and configurability as a reusable library. The primary changes include replacing the hard-coded singleton with a factory pattern and upgrading the simple boolean mute system to a flexible, theme-based one.

### Detailed Changes

1.  **Implemented a Factory Pattern for `UIManager`:**
    - **Problem:** The previous implementation created a singleton `ui` instance directly within the `ui.py` module. This made it impossible for end-users of the library to provide a custom theme configuration, as the instance was created before their code could run.
    - **Solution:**
        - The singleton instance and convenience aliases were removed from `ui.py`.
        - A new factory function, `init_ui()`, was introduced in `__init__.py`. This function manages a global `_ui_instance` and initializes it with an optional `custom_theme_config` on its first call.
        - The `__init__.py` now exports both the factory function (`init_ui`) and a default-initialized `ui` instance, providing both immediate usability and advanced configuration.

2.  **Upgraded to a Flexible Muting System:**
    - **Problem:** The previous `mute`/`unmute` functionality relied on a single boolean flag (`_is_muted`), making it an all-or-nothing feature. There was no way to suppress only specific types of messages (e.g., 'info' or 'warning').
    - **Solution:**
        - The `_is_muted` boolean flag was replaced with a `_muted_themes` set.
        - The `mute()`, `unmute()`, and `muted()` methods were refactored to accept optional theme names (`*themes`).
        - Calling `ui.mute()` with no arguments adds a special `__all__` token to the set, enabling a global mute.
        - Calling `ui.mute('info', 'warning')` will now only suppress 'info' and 'warning' messages.
        - The `_print_themed()` method was updated to check this set before printing.
        - The `render()` method was updated to only react to the global `__all__` mute, as it is not theme-specific.

3.  **Corrected Docstring Placement:**
    - In accordance with PEP 257, the docstrings for the `_print_themed` and `render` methods were moved to be the first statement in their respective function bodies.

### Technical Notes

- The introduction of the factory pattern in `__init__.py` is the most critical architectural change. It ensures that the library is truly configurable and reusable.
- The use of a `set` for the muting system is more idiomatic and efficient for checking the mute state of a given theme.
- The API is now more consistent. All interactions (e.g., `ui.success()`, `ui.mute()`, `with ui.muted():`) are performed through the `ui` object, which is the standard practice for object-oriented libraries.

### Verification Steps

- The changes were developed iteratively based on direct feedback.
- A logical review of the code confirms that the factory pattern correctly allows for initialization with a custom theme.
- A static analysis of the code confirms that the new muting logic correctly checks the `_muted_themes` set for both global and theme-specific mutes.
- The code structure was validated against the user's detailed refactoring plan.
