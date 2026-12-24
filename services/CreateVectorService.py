import numpy as np


class CreateVectorService:
    def __init__(self, words, texts):
        self.words = words
        self.count = len(words)
        self.texts = texts
        self.word_to_idx = {word: idx for idx, word in enumerate(words)}

    def __call__(self):
        vectors = {}
        for name, doc in self.texts.items():
            vectordoc = np.zeros(self.count, dtype=int)
            tokensDoc = doc.split(" ")

            for tokenDoc in tokensDoc:
                if tokenDoc in self.word_to_idx:
                    idx = self.word_to_idx[tokenDoc]
                    vectordoc[idx] += 1

            vectors[name] = vectordoc
        self.get_readable_vectors(vectors)
        return vectors

    def get_readable_vectors(self, vectors):
        for name, vec in vectors.items():
            readable = {}
            for idx, value in enumerate(vec):
                if value > 0:
                    readable[self.words[idx]] = int(value)
            print(f"\n📄 {name}:")
            print(readable)  # Красивый вывод