"""Compatibility shim for older import paths used in tests.

Exports ``AutonomousLoop`` so that ``from ai_agent.agent.loop import AutonomousLoop``
continues to work.
"""

from ..loop import AutonomousLoop
