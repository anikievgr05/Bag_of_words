from pathlib import Path

class GetDocumentsService:
    def __init__(self, folder: str):
        self.folder = Path(folder)
        pass

    def __call__(self):
        folder = Path(self.folder)
        files = {}

        for file in folder.iterdir():
            files[file.name] = file.read_text()

        return files
