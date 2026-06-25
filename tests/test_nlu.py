import pytest
from ai_agent.nlu import NLU

def test_nlu_generates_output():
    nlu = NLU()
    out = nlu.generate("Hello world")
    # The model should at least return a non‑empty string containing the prompt
    assert isinstance(out, str)
    assert len(out) > 0
    # For distilgpt2 the generated text typically contains the original prompt
    assert "Hello" in out
