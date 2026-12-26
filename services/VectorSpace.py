from actions.CreateBowVectorAction import CreateBowVectorAction
from actions.CreateIDFAction import CreateIDFAction
from actions.CreateTFAction import CreateTFAction
from actions.CreateTF_IDFAction import CreateTF_IDFAction

class VectorSpace:
    vocabulary: list
    corpus: dict

    def __init__(self, corpus: dict, vocabulary: list):
        self.vocabulary = vocabulary
        self.corpus = corpus
        self.idf = None
        self.tfidf = None

    def __call__(self) -> dict:
        vectors = CreateBowVectorAction(self.vocabulary, self.corpus)()
        self.idf = CreateIDFAction(vectors)()
        tf = CreateTFAction(self.corpus, vectors)()
        self.tfidf = CreateTF_IDFAction(tf, self.idf)()
        return self.tfidf

