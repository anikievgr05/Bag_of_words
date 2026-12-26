import os
from dotenv import load_dotenv

from actions.GetDocumentsAction import GetDocumentsAction
from actions.NormalizeTextAction import NormalizeTextAction

class ParsDocs:

    path: str


    def __init__(self):
        load_dotenv()

        if os.getenv("DOC_PATH") == "":
            raise Exception("Переменная env не определена")
        else:
            self.path = os.getenv("DOC_PATH")

    def __call__(self) -> dict:
        textDocs = self._private_getTextDocs(self.path)
        textDocs = self._private_normalizeTextDocs(textDocs)
        return textDocs

    def _private_getTextDocs(self, path: str) -> dict:
        return GetDocumentsAction(path)()

    def _private_normalizeTextDocs(self, doc: dict) -> dict:
        return NormalizeTextAction(doc)()