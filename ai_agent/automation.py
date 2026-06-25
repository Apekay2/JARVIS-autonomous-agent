"""OS‑level automation utilities using ``pyautogui``.

The functions provided are simple wrappers around ``pyautogui`` actions.
They are deliberately minimal – the scaffold focuses on structure, not
full implementations.
"""

import pyautogui

def click_at(x: int, y: int) -> None:
    """Move the cursor to ``(x, y)`` and perform a left click."""
    pyautogui.moveTo(x, y)
    pyautogui.click()

def move_mouse(x: int, y: int, duration: float = 0.2) -> None:
    """Smoothly move the mouse to ``(x, y)`` over ``duration`` seconds."""
    pyautogui.moveTo(x, y, duration=duration)
