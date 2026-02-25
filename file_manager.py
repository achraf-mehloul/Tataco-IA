import fitz  
from PIL import Image

class FileManager:
    def __init__(self):
        self.doc = None
        self.page_count = 0

    def open_pdf(self, path):
        self.doc = fitz.open(path)
        self.page_count = self.doc.page_count

    def get_page(self, index):
        """
        ترجع PIL Image من الصفحة المطلوبة
        """
        if self.doc is None:
            raise ValueError("PDF ما محلولش!")
        if index < 0 or index >= self.page_count:
            raise IndexError("الصفحة خارج النطاق!")

        page = self.doc.load_page(index)
        pix = page.get_pixmap()
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        return img