import numpy as np


class IDFService:
    def __init__(self, vectors):
        self.vectors = vectors
        self.N = len(vectors)
        self.vocab_size = len(next(iter(vectors.values())))

    def __call__(self):
        df = np.zeros(self.vocab_size)

        for vec in self.vectors.values():
            df += (vec > 0).astype(int)

        idf_vector = np.log(self.N / np.maximum(df, 1))

        return idf_vector