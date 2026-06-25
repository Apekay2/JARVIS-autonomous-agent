import pytest
from ai_agent.planner import Planner

@pytest.mark.parametrize("nlu_output,expected_intent", [
    ("Please click at 100,200", "click"),
    ("Can you speak the result?", "speak"),
    ("Move the mouse to 50,50", "move_mouse"),
    ("Just say hello", "speak"),
])
def test_planner_intents(nlu_output, expected_intent):
    planner = Planner()
    intent, payload = planner.plan(nlu_output)
    assert intent == expected_intent
    # Basic payload checks
    if intent in {"click", "move_mouse"}:
        assert isinstance(payload, tuple) and len(payload) == 2
    else:
        assert isinstance(payload, str)
