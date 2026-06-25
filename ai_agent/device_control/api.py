"""Device control stub module.

Defines a simple ``DeviceController`` class with placeholder methods for
interacting with smart devices (e.g., lights, thermostats). The actual
implementation would depend on the specific APIs or protocols.
"""

class DeviceController:
    def __init__(self):
        pass

    # Existing high‑level actions -------------------------------------------------
    def turn_on(self, device_id: str) -> None:
        print(f"[Device] Turning on {device_id}")

    def turn_off(self, device_id: str) -> None:
        print(f"[Device] Turning off {device_id}")

    def set_state(self, device_id: str, state: dict) -> None:
        print(f"[Device] Setting {device_id} to {state}")

    # New OS‑automation helpers required by tests -------------------------------
    def move_mouse(self, x: int, y: int) -> None:
        """Delegate to ``pyautogui.moveTo`` – safe‑guarded by a stub when the lib is missing."""
        try:
            import pyautogui
            pyautogui.moveTo(x, y)
        except Exception:
            print(f"[Device] move_mouse to ({x},{y}) (pyautogui not available)")

    def click(self) -> None:
        """Delegate to ``pyautogui.click`` – safe‑guarded by a stub when the lib is missing."""
        try:
            import pyautogui
            pyautogui.click()
        except Exception:
            print("[Device] click (pyautogui not available)")
