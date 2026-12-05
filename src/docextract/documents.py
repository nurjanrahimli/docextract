from pathlib import Path


class Document:
    def __init__(self, path):
        self.path = Path(path)

    def extension(self):
        return self.path.suffix.lstrip(".").lower()

    def __repr__(self):
        return f"{type(self).__name__}(path='{self.path}')"


class PdfDocument(Document):
    def __init__(self, path, page_count):
        super().__init__(path)
        self.page_count = page_count
