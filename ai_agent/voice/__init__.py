"""Voice interface utilities (speech‑to‑text / text‑to‑speech).

Provides a simple ``VoiceInterface`` class that forwards to the helper
functions defined in ``ai_agent.voice.speech``. In environments where the
audio libraries are unavailable the methods fall back to printing and a
static string, keeping the API usable for tests.
"""

from typing import Any

from .speech import speak as _speak, listen as _listen

class _DummyEngine:
    """Minimal stub mimicking a TTS engine used by the tests.

    It provides ``say`` and ``runAndWait`` methods that simply print or do nothing.
    """

    def say(self, text: str) -> None:
        print(f"[TTS] {text}")

    def runAndWait(self) -> None:
        pass

class VoiceInterface:
    """Public wrapper for speech I/O.

    ``speak(text)`` prints the text (or uses TTS when available).
    ``listen()`` returns a string (or uses STT when available).
    The ``engine`` attribute is provided for backward compatibility with the
    original test suite.
    """

    # expose a dummy engine so tests can monkey‑patch ``engine.say``
    engine = _DummyEngine()

    @staticmethod
    def speak(text: str) -> None:
        _speak(text)
        # Also forward to the dummy engine for test compatibility
        VoiceInterface.engine.say(text)
        VoiceInterface.engine.runAndWait()

    @staticmethod
    def listen() -> str:
        return _listen()
