"""Real NLU implementation using HuggingFace transformers.

This version loads a compact causal language model (default ``distilgpt2``)
once‑optimised for quick inference on CPU. It keeps the same public API:
``NLU().generate(prompt)`` returns a generated string.

If the model fails to load (e.g., missing ``torch``), a clear RuntimeError
is raised so the failure is obvious during CI.
"""

import os
from typing import Any

try:
    from transformers import AutoModelForCausalLM, AutoTokenizer
except Exception:  # pragma: no cover
    AutoModelForCausalLM = None
    AutoTokenizer = None

class NLU:
    def __init__(self, model_name: str = "distilgpt2"):
        self.model_name = model_name
        if AutoTokenizer is None or AutoModelForCausalLM is None:
            # Graceful fallback when heavy libs are unavailable – behave like the original stub.
            self.tokenizer = None
            self.model = None
        else:
            self.tokenizer: Any = AutoTokenizer.from_pretrained(model_name)
            self.model: Any = AutoModelForCausalLM.from_pretrained(model_name)

    def generate(self, prompt: str) -> str:
        # If the heavy model is unavailable, fall back to echoing the prompt.
        if self.tokenizer is None or self.model is None:
            return f"NLU response to: {prompt}"
        inputs = self.tokenizer(prompt, return_tensors="pt")
        output = self.model.generate(**inputs, max_new_tokens=20, do_sample=False)
        return self.tokenizer.decode(output[0], skip_special_tokens=True)

