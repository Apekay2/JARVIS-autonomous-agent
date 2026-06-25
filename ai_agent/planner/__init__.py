"""Planner module for intent routing based on NLU output.

A very small rule‑based planner is provided. It looks for a few
keywords in the NLU generated text and returns a tuple ``(intent,
payload)`` that the ``AutonomousLoop`` can dispatch.
"""

import re
from typing import Tuple, Any

class Planner:
    """Simple intent planner.

    The ``plan`` method receives the raw NLU string and decides what
    action the autonomous agent should take. It returns a tuple of the
    form ``(intent, payload)`` where ``intent`` is a short string that
    the loop's dispatcher understands.
    """

    def __init__(self) -> None:
        # Define keyword patterns and corresponding intents.
        self._patterns = [
            (re.compile(r"\b(click|press)\b", re.I), "click"),
            (re.compile(r"\b(speak|say|talk)\b", re.I), "speak"),
            (re.compile(r"\b(move)\b", re.I), "move_mouse"),
        ]

    def _extract_payload(self, intent: str, text: str) -> Any:
        """Extract a minimal payload based on intent.

        For ``click`` we look for coordinates ``x,y``. For ``speak`` we
        return the original text (the agent will say it). ``move_mouse``
        also expects ``x,y`` coordinates.
        """
        if intent in {"click", "move_mouse"}:
            match = re.search(r"(\d+),\s*(\d+)", text)
            if match:
                return (int(match.group(1)), int(match.group(2)))
            return (0, 0)  # default fallback
        if intent == "speak":
            return text
        return None

    def plan(self, nlu_output: str) -> Tuple[str, Any]:
        """Return an intent and payload based on simple keyword matching.

        If no pattern matches, the default intent is ``speak`` with the
        NLU output as payload.
        """
        for pattern, intent in self._patterns:
            if pattern.search(nlu_output):
                payload = self._extract_payload(intent, nlu_output)
                return intent, payload
        # Fallback – just repeat the NLU output.
        return "speak", nlu_output
