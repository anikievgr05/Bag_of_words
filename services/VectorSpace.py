from pathlib import Path


from actions.CreateBowVectorAction import CreateBowVectorAction
from actions.CreateIDFAction import CreateIDFAction
from actions.CreateTFAction import CreateTFAction
from actions.CreateTF_IDFAction import CreateTF_IDFAction

class VectorSpace:
    vocabulary: dict
    corpus:dict

    def __init__(self, corpus: dict):
        vocabulary = Path("vocabulary.txt").read_text(encoding="utf-8")
        self.vocabulary = vocabulary.split(" ")
        self.corpus = corpus

    def __call__(self) -> dict:
        vectors = CreateBowVectorAction(self.vocabulary, self.corpus)()
        idf = CreateIDFAction(vectors)()
        tf = CreateTFAction(self.corpus, vectors)()
        tg_idf = CreateTF_IDFAction(tf, idf)()
        print(tg_idf)
        return vectors

