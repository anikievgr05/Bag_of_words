from tqdm import tqdm


class Vocabulary:

    def __init__(self, corpus: dict) -> None:
        self.corpus = corpus

    def __call__(self) -> dict:
        vocabulary = self._build_vocabulary(self.corpus)
        with open("vocabulary.txt", "w", encoding="utf-8") as f:
            f.write(" ".join(vocabulary))

        return vocabulary

    def _build_vocabulary(self, corpus: dict) -> list:
        vocabulary = []

        with tqdm(total=len(corpus), desc="📄 Составвляю словарь") as pbar:
            for name, doc in corpus.items():
                for tokens_doc in doc.split():
                    vocabulary.append(tokens_doc)
                pbar.update(1)

        return list(dict.fromkeys(vocabulary))

