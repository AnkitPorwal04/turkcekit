"""Türkçe metinlerden internet adresine uygun "slug" üretme."""

import re
import unicodedata

from .harf import kucuk_harf

__all__ = ["slug", "ascii_yap"]

_ASCII_TABLO = str.maketrans(
    {
        "ç": "c", "Ç": "C",
        "ğ": "g", "Ğ": "G",
        "ı": "i", "İ": "I",
        "ö": "o", "Ö": "O",
        "ş": "s", "Ş": "S",
        "ü": "u", "Ü": "U",
        "â": "a", "Â": "A",
        "î": "i", "Î": "I",
        "û": "u", "Û": "U",
    }
)


def ascii_yap(metin: str) -> str:
    """Türkçe harfleri en yakın İngilizce (ASCII) karşılıklarına çevirir.

    >>> ascii_yap("Çağrı Öğüt")
    'Cagri Ogut'
    """
    metin = metin.translate(_ASCII_TABLO)
    # Kalan aksanlı harflerin (é, ñ gibi) aksanlarını at.
    metin = unicodedata.normalize("NFKD", metin)
    return "".join(c for c in metin if not unicodedata.combining(c))


def slug(metin: str, ayirici: str = "-") -> str:
    """Metni internet adreslerinde kullanılabilecek hale getirir.

    >>> slug("Çok Güzel Bir İstanbul Gezisi!")
    'cok-guzel-bir-istanbul-gezisi'
    >>> slug("Türkçe metin araçları", ayirici="_")
    'turkce_metin_araclari'
    """
    metin = ascii_yap(kucuk_harf(metin)).lower()
    metin = re.sub(r"[^a-z0-9]+", ayirici, metin)
    return metin.strip(ayirici)
