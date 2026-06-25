"""Simple in‑memory vector store stub.

The real implementation would use FAISS or another similarity search
library. For the scaffold we provide a minimal class that stores
embeddings and allows a naive cosine similarity lookup.
"""

import math
from typing import List, Tuple

import json
import os
import numpy as np

class VectorStore:
    def __init__(self, dim: int, persist_path: str | None = None):
        self.dim = dim
        self._vectors: List[Tuple[Dict, List[float]]] = []
        self.persist_path = persist_path
        if persist_path and os.path.exists(persist_path):
            self.load(persist_path)

    def add(self, vector: np.ndarray, metadata: Dict) -> None:
        """Add a vector with associated metadata.
        ``vector`` must be a 1‑D ``numpy.ndarray`` of length ``self.dim``.
        """
        if vector.shape != (self.dim,):
            raise ValueError(f"Vector must have shape ({self.dim},), got {vector.shape}")
        self._vectors.append((metadata, vector.tolist()))

    def _cosine(self, a: List[float], b: List[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = math.sqrt(sum(x * x for x in a))
        norm_b = math.sqrt(sum(y * y for y in b))
        return dot / (norm_a * norm_b + 1e-9)

    def search(self, query_vec: np.ndarray, top_k: int = 5) -> List[Tuple[Dict, float]]:
        """Return the *metadata* and similarity score for the nearest vectors.
        Simple cosine similarity against all stored entries.
        """
        if query_vec.shape != (self.dim,):
            raise ValueError(f"Query vector must have shape ({self.dim},), got {query_vec.shape}")
        q = query_vec.tolist()
        results = [(meta, self._cosine(vec, q)) for meta, vec in self._vectors]
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]

    # ---------------------------------------------------------------------
    # Persistence helpers
    # ---------------------------------------------------------------------
    def save(self, path: str | None = None) -> None:
        """Save stored vectors and metadata to ``path`` (JSON format).
        If ``path`` is omitted, ``self.persist_path`` is used.
        """
        target = path or self.persist_path
        if not target:
            raise ValueError("No path provided for saving vector store")
        with open(target, "w", encoding="utf-8") as f:
            json.dump({"dim": self.dim, "vectors": self._vectors}, f)

    def load(self, path: str | None = None) -> None:
        """Load vectors and metadata from ``path`` (JSON format)."""
        target = path or self.persist_path
        if not target or not os.path.exists(target):
            raise FileNotFoundError(f"Vector store file not found: {target}")
        with open(target, "r", encoding="utf-8") as f:
            data = json.load(f)
        if data.get("dim") != self.dim:
            raise ValueError("Stored dim does not match VectorStore dim")
        self._vectors = data.get("vectors", [])
