"""Türk alfabesine göre sıralama.

Python'un yerleşik ``sorted()`` fonksiyonu harfleri Unicode numarasına göre
sıralar, bu yüzden "ç", "ş", "ü" gibi harfler listenin en sonuna gider::

    sorted(["şeker", "çay", "sabun", "elma"])
    ->  ['elma', 'sabun', 'çay', 'şeker']   (yanlış)

Bu modül doğru Türk alfabesi sırasını kullanır.
"""

from typing import Iterable, List, Tuple

from .harf import kucuk_harf

__all__ = ["sirala", "sirala_anahtari"]

# q, w ve x Türk alfabesinde yok; en yakın harflerin arkasına koyuyoruz.
_ALFABE = "abcçdefgğhıijklmnoöpqrsştuüvwxyz"
_SIRA = {harf: i for i, harf in enumerate(_ALFABE)}


def _harf_anahtari(c: str) -> Tuple[int, int, str]:
    if c in _SIRA:
        return (2, _SIRA[c], "")
    if c.isdigit():
        return (1, int(c) if c in "0123456789" else 0, c)
    if c.isalpha():
        # Türk alfabesi dışındaki harfler (é, ß vb.) en sona.
        return (3, 0, c)
    # Boşluk ve noktalama işaretleri en başa.
    return (0, 0, c)


def sirala_anahtari(metin: str) -> tuple:
    """``sorted(..., key=sirala_anahtari)`` ile kullanılacak anahtar.

    Önce büyük/küçük harf ayrımı yapmadan sıralar; eşitlik olursa
    orijinal metne bakar ki sonuç her zaman aynı olsun.
    """
    kucuk = kucuk_harf(metin)
    return (tuple(_harf_anahtari(c) for c in kucuk), metin)


def sirala(metinler: Iterable[str], ters: bool = False) -> List[str]:
    """Metinleri Türk alfabesine göre sıralar ve yeni bir liste döndürür.

    >>> sirala(["şeker", "çay", "sabun", "elma", "ılık", "ikra"])
    ['çay', 'elma', 'ılık', 'ikra', 'sabun', 'şeker']
    """
    return sorted(metinler, key=sirala_anahtari, reverse=ters)
