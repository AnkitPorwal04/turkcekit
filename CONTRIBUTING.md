# Katkı rehberi

Katkı yapmak istediğiniz için teşekkürler!

## Geliştirme ortamını kurmak

```bash
git clone https://github.com/bdurrahman/turkcekit.git
cd turkcekit
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[test]"
```

## Testleri çalıştırmak

```bash
pytest
```

## Pull request göndermeden önce

1. Yeni bir özellik ya da düzeltme için test ekleyin.
2. `pytest` komutunun hatasız bittiğinden emin olun.
3. Değişikliği `CHANGELOG.md` dosyasının "Yayınlanmamış" bölümüne bir satırla yazın.
4. Yeni fonksiyonların Türkçe açıklaması (docstring) ve bir örneği olsun.

Bağımlılık eklemekten kaçınıyoruz: `turkce-metin` hiçbir ek paket gerektirmemeli.
