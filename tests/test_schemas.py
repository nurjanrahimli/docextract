from docextract.schemas import Invoice


def test_tr_formati():
    inv = Invoice(vendor="X", total="1.250,50")
    assert inv.total == 1250.5


def test_abd_formati():
    inv = Invoice(vendor="X", total="1,250.50")
    assert inv.total == 1250.5
