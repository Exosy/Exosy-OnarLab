"""Kitaplık: kitap arama ve sıralama."""
import html
import sqlite3

from onarlab.web import sayfa


class Uygulama:
    def __init__(self):
        self.db = sqlite3.connect(":memory:", check_same_thread=False)
        self.db.executescript("""
            CREATE TABLE kitaplar (ad TEXT, yazar TEXT);
            INSERT INTO kitaplar VALUES ('Kürk Mantolu Madonna', 'Sabahattin Ali'),
                ('Tutunamayanlar', 'Oğuz Atay'), ('Saatleri Ayarlama Enstitüsü', 'Ahmet Hamdi Tanpınar');
            CREATE TABLE uyeler (eposta TEXT, telefon TEXT);
            INSERT INTO uyeler VALUES ('ayse@ornek.example', '0555 000 00 01');
        """)

    def __call__(self, istek):
        aranan = istek.sorgu.get("q", "")
        # Sütun adı ? ile gönderilemez. İzin verilen adlardan biri değilse varsayılana dönülür.
        sirala = {"ad": "ad", "yazar": "yazar"}.get(istek.sorgu.get("sirala"), "ad")
        satirlar = self.db.execute(
            f"SELECT ad, yazar FROM kitaplar WHERE ad LIKE ? ORDER BY {sirala}", (f"%{aranan}%",)).fetchall()
        liste = "".join(f"<li>{html.escape(ad)}, {html.escape(yazar)}</li>" for ad, yazar in satirlar)
        return sayfa("Kitaplık", f"""<form action="/"><input name="q" value="{html.escape(aranan)}">
<select name="sirala"><option>ad<option>yazar</select> <button>Ara</button></form><ul>{liste}</ul>""")
