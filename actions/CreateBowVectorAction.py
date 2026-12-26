import numpy as np
from tqdm import tqdm

class CreateBowVectorAction:
    vocabulary: dict
    corpus: dict

    def __init__(self, vocabulary: dict, corpus: dict):
        self.vocabulary = vocabulary
        self.corpus = corpus

    def __call__(self) -> dict:
        vectors = {}
        indx = {word: idx for idx, word in enumerate(self.vocabulary)}
        with tqdm(total=len(self.corpus), desc="📄 Создаю вектора", unit="файл") as pbar:
            for name, doc in self.corpus.items():
                tokens = doc.split(" ")
                vector = np.zeros(len(self.vocabulary), dtype=int)
                for token in tokens:
                    if token in indx:
                        idx = indx[token]
                        vector[idx] += 1
                pbar.update(1)
                vectors[name] = vector

        return vectors