class CreateDictionaryService:
    def __init__(self, docs):
        self.docs = docs

    def __call__(self):
        words = []
        for name, text in self.docs.items():
            for token in text.split():
                if token not in words:
                    words.append(token)
        return words