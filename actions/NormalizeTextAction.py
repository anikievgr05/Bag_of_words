from tqdm import tqdm


class NormalizeTextAction:
    item: str | dict

    def __init__(self, item: str | dict) -> None:
        self.item = item

    def __call__(self) -> str | dict:

        if isinstance(self.item, str):
            data = self._private_normalize_text(self.item)
        elif isinstance(self.item , dict):
            data = self._private_normalize_docs(self.item)
        else:
            raise Exception('Не верный тип данных')

        return data

    def _private_normalize_docs(self, docs: dict) -> dict:
        textDocs = {}

        with tqdm(total=len(docs), desc="📄 Нормализую текста файлов", unit="файл") as pbar:
            for name, text in docs.items():
                textDocs[name] = self._private_normalize_text(text)
                pbar.update(1)
        return textDocs

    def _private_normalize_text(self, text: str) -> str:
        text = text.lower()
        text = text.replace('\n', '')
        text = text.replace(',', '')
        text = text.replace('.', '')
        text = text.replace('—', '')
        return text