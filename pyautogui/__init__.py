"""Dummy pyautogui module for test environment.

Provides no‑op ``moveTo`` and ``click`` functions so that tests can
monkey‑patch them without requiring the real library.
"""

def moveTo(x, y):
    # No‑op placeholder – in real code this would move the mouse cursor.
    pass

def click():
    # No‑op placeholder – in real code this would perform a mouse click.
    pass
