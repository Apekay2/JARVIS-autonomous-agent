import builtins
import pytest
from unittest.mock import patch
from ai_agent.loop import AutonomousLoop

def fake_input_provider_factory(responses):
    """Create an input provider that returns items from *responses* list."""
    it = iter(responses)
    return lambda: next(it)

def test_autonomous_loop_single_step(monkeypatch):
    # Provide a single dummy input and then stop the loop.
    responses = ["test input"]
    loop = AutonomousLoop(input_provider=fake_input_provider_factory(responses))
    # Patch the _dispatch method to avoid side effects and capture calls.
    dispatched = []
    def fake_dispatch(intent, payload):
        dispatched.append((intent, payload))
        # Stop after first dispatch to end the loop.
        loop.stop()
    monkeypatch.setattr(loop, "_dispatch", fake_dispatch)
    # Run a single step via run (it will stop after first iteration).
    loop.run()
    assert len(dispatched) == 1
    # The planner should have returned an intent; we don't assert exact value here.
    assert isinstance(dispatched[0][0], str)
