from pathlib import Path

from arsenal.forensics.amprente import amprenta_fisier, scaneaza, tip


PROBE = Path(__file__).parent / "probe"


def test_tip_din_magic():
    assert tip(b"\x89PNG") == "PNG"
    assert tip(b"%PDF-1.4") == "PDF"
    assert tip(b"PK\x03\x04") == "ZIP"
    assert tip(b"text") == "necunoscut"


def test_amprenta_png():
    rezultat = amprenta_fisier(PROBE / "imagine.png")
    assert rezultat["tip"] == "PNG"
    assert rezultat["sha256"] == "ea3a9848da7e6c1d"


def test_scaneaza_toate():
    rezultat = scaneaza(PROBE)
    assert [fisa["nume"] for fisa in rezultat] == [
        "arhiva.zip", "imagine.png", "note.txt", "raport.pdf"
    ]
