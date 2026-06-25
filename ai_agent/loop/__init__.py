"""Persistent autonomous loop implementation.

The loop runs indefinitely (or until a stop condition) and processes
NLU input, dispatches actions via the Planner, and optionally performs
background tasks such as vector‑store updates.
"""

import threading
import time
from typing import Any, Callable

from ..planner import Planner
from ..nlu import NLU

class AutonomousLoop:
    """Core loop that continuously reads user input, plans, and executes.

    The loop can be started with ``AutonomousLoop().run()``. It spawns a
    background thread that sleeps briefly between iterations to avoid
    busy‑waiting.
    """

    def __init__(self, input_provider: Callable[[], str] | None = None):
        self.nlu = NLU()
        self.planner = Planner()
        # If no input provider is given, use a simple console prompt.
        self.input_provider = input_provider or (lambda: input("You: "))
        self._stop_event = threading.Event()
        # expose voice interface for tests
        from ..voice import VoiceInterface
        self.voice = VoiceInterface

    def _dispatch(self, intent: str, payload: Any) -> None:
        """Dispatch an intent to the appropriate handler.

        Currently the Planner returns a tuple ``(intent, payload)``.
        Handlers can be expanded later.
        """
        if intent == "speak":
            # Placeholder: print the response; real implementation would use voice.
            print(f"Agent says: {payload}")
        elif intent == "click":
            # OS‑level automation placeholder – real code would use pyautogui.
            print(f"[OS] Click at {payload}")
        else:
            print(f"[WARN] Unknown intent: {intent}")

    def step(self, raw: str | None = None) -> str:
        """Perform a single iteration of the loop.

        Returns the NLU output string for test verification.
        1. Get raw user input (or use ``raw`` argument if supplied).
        2. Run NLU to generate a response.
        3. Let the Planner decide what to do.
        4. Dispatch the chosen action.
        """
        if raw is None:
            raw = self.input_provider()
        nlu_output = self.nlu.generate(raw)
        intent, payload = self.planner.plan(nlu_output)
        self._dispatch(intent, payload)
        return nlu_output

    def run(self) -> None:
        """Run the loop until ``stop`` is called.
        """
        print("[AutonomousLoop] Starting persistent loop. Press Ctrl+C to exit.")
        try:
            while not self._stop_event.is_set():
                self.step()
                # Small pause to avoid tight CPU usage.
                time.sleep(0.2)
        except KeyboardInterrupt:
            print("\n[AutonomousLoop] Interrupted by user.")
        finally:
            self.stop()

    def stop(self) -> None:
        self._stop_event.set()
        print("[AutonomousLoop] Stopped.")
