from docextract.documents import PdfDocument


def main() -> None:
    p = PdfDocument("tez.pdf", 120)
    print(p, p.extension())
