import numpy as np
import pytest
from ai_agent.nlu import NLU
from ai_agent.device import DeviceController
from ai_agent.memory.vector_store import VectorStore
from ai_agent.voice import VoiceInterface
from ai_agent.agent.loop import AutonomousLoop

def test_nlu_generate():
    nlu = NLU()
    out = nlu.generate("Hello")
    assert isinstance(out, str) and len(out) > 0

def test_device_controller_methods(monkeypatch):
    dc = DeviceController()
    monkeypatch.setattr('pyautogui.moveTo', lambda x, y: None)
    monkeypatch.setattr('pyautogui.click', lambda: None)
    dc.move_mouse(10, 10)
    dc.click()

def test_vector_store_add_and_search():
    store = VectorStore(dim=4)
    vec = np.array([1.0, 2.0, 3.0, 4.0], dtype='float32')
    store.add(vec, {"id": 1})
    results = store.search(np.array([1.0, 2.0, 3.0, 4.0], dtype='float32'))
    assert results[0][0]["id"] == 1

def test_voice_interface_speak(monkeypatch):
    vi = VoiceInterface()
    monkeypatch.setattr(vi.engine, 'say', lambda text: None)
    monkeypatch.setattr(vi.engine, 'runAndWait', lambda: None)
    vi.speak("test")

def test_autonomous_loop_step(monkeypatch):
    loop = AutonomousLoop()
    monkeypatch.setattr(loop.voice, 'speak', lambda text: None)
    resp = loop.step("Hello")
    assert isinstance(resp, str)
