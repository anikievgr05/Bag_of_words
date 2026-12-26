import numpy as np


class CreateTFAction:
    def __init__(self, docs, vectors):
        self.docs = docs
        self.vectors = vectors

    def __call__(self) -> dict:
        tf_vectors = {}

        for name, vec in self.vectors.items():
            total_words = np.sum(vec)

            if total_words > 0:
                tf_vec = vec / total_words
            else:
                tf_vec = vec

            tf_vectors[name] = tf_vec

        return tf_vectors