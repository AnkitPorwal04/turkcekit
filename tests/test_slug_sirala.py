import pytest

from turkce_metin import ascii_yap, sirala, slug


@pytest.mark.parametrize(
    "girdi, beklenen",
    [
        ("Çok Güzel Bir İstanbul Gezisi!", "cok-guzel-bir-istanbul-gezisi"),
        ("IŞIK ve Ilık", "isik-ve-ilik"),
        ("  --Merhaba,   Dünya--  ", "merhaba-dunya"),
        ("Kâğıt Hâlâ", "kagit-hala"),
        ("Café 2024", "cafe-2024"),
        ("", ""),
    ],
)
def test_slug(girdi, beklenen):
    assert slug(girdi) == beklenen


def test_slug_ayirici():
    assert slug("Türkçe metin araçları", ayirici="_") == "turkce_metin_araclari"


def test_ascii_yap_buyuk_harfi_korur():
    assert ascii_yap("Çağrı Öğüt") == "Cagri Ogut"


def test_sirala_turk_alfabesi():
    girdi = ["şeker", "çay", "sabun", "elma", "ılık", "ikra", "üzüm", "ufuk", "ğ"]
    assert sirala(girdi) == [
        "çay",
        "elma",
        "ğ",
        "ılık",
        "ikra",
        "sabun",
        "şeker",
        "ufuk",
        "üzüm",
    ]


def test_sirala_buyuk_kucuk_harf_karisik():
    assert sirala(["Zeynep", "ahmet", "Çiğdem", "İsmail", "Işık"]) == [
        "ahmet",
        "Çiğdem",
        "Işık",
        "İsmail",
        "Zeynep",
    ]


def test_sirala_ters():
    assert sirala(["a", "ç", "c"], ters=True) == ["ç", "c", "a"]


def test_sirala_on_ek():
    assert sirala(["kalem", "kal", "ka"]) == ["ka", "kal", "kalem"]


def test_sirala_orijinal_listeyi_degistirmez():
    liste = ["b", "a"]
    sirala(liste)
    assert liste == ["b", "a"]
