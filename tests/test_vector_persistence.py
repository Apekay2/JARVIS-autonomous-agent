import numpy as np
import os
from ai_agent.memory.vector_store import VectorStore

def test_vector_store_save_load(tmp_path):
    path = os.path.join(tmp_path, "store.json")
    store = VectorStore(dim=3, persist_path=path)
    vec = np.array([0.1, 0.2, 0.3], dtype='float32')
    store.add(vec, {"id": 42})
    store.save()
    # Create a fresh instance that loads from the file
    store2 = VectorStore(dim=3, persist_path=path)
    results = store2.search(np.array([0.1, 0.2, 0.3], dtype='float32'))
    assert results[0][0]["id"] == 42
