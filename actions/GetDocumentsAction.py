import os
from pathlib import Path
from tqdm import tqdm

class GetDocumentsAction:
    path: str

    def __init__(self, path: str):
        self.path = Path(path)
        self.count = len([f for f in os.listdir(self.path)])

    def __call__(self) -> dict:
        folder = Path(self.path)

        files = {}

        with tqdm(total=self.count, desc="📄 Чтение файлов", unit="файл") as pbar:
            #  пробегаемся по каждому файлу
            for file in folder.iterdir():
                if file.is_file():
                    files[file.name] = file.read_text(encoding="utf-8")
                pbar.update(1)
        return files