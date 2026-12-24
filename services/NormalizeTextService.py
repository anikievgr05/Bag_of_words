class NormalizeTextService:
    def __init__(self, documents: object):
        self.documents = documents

    def __call__(self):
        normText = {}
        for name, document in self.documents.items():
            normText[name] = self.normalize(document)
        return normText

    def normalize(self, text):
        text = text.lower()
        text = text.replace('\n', '')
        text = text.replace(',', '')
        text = text.replace('.', '')
        text = text.replace('—', '')
        return text