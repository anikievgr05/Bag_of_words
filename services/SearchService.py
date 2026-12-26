import numpy as np

from actions.CreateBowVectorAction import CreateBowVectorAction
from actions.CreateTFAction import CreateTFAction
from actions.NormalizeTextAction import NormalizeTextAction


class SearchService:

    def __init__(self, vocabulary: list, idf_vector: np.ndarray, tfidf_vectors: dict):
        self.vocabulary = vocabulary
        self.idf_vector = idf_vector
        self.tfidf_vectors = tfidf_vectors

    def __call__(self, query: str, top_k: int = 5) -> list:
        query_vector = self._build_query_vector(query)

        norm_q = np.linalg.norm(query_vector)
        if norm_q == 0:
            return []

        results = []
        for name, doc_vector in self.tfidf_vectors.items():
            norm_d = np.linalg.norm(doc_vector)
            if norm_d == 0:
                continue

            score = float(np.dot(query_vector, doc_vector) / (norm_q * norm_d))
            if score > 0:
                results.append((name, score))

        results.sort(key=lambda item: item[1], reverse=True)
        return results[:top_k]

    def _build_query_vector(self, query: str) -> np.ndarray:
        query = NormalizeTextAction(query)()
        bow = CreateBowVectorAction(self.vocabulary, {"query": query})()
        tf = CreateTFAction(None, bow)()["query"]
        return tf * self.idf_vector
