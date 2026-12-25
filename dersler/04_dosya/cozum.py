"""Belgeler: dosya okuma."""
import html
from pathlib import Path

from onarlab.web import sayfa

BELGELER = (Path(__file__).parent / "veri" / "belgeler").resolve()


class Uygulama:
    def __call__(self, istek):
        ad = istek.sorgu.get("dosya", "")
        if ad:
            # Önce yolun gerçekte nereye gittiği bulunur, sonra klasörün içinde olup olmadığına bakılır.
            # Metin olarak startswith ile bakmak yetmez: "belgeler-ozel" de "belgeler" ile başlar.
            yol = (BELGELER / ad).resolve()
            if not yol.is_relative_to(BELGELER) or not yol.is_file():
                return sayfa("Belge bulunamadı", "", 404)
            return sayfa("Belge", f"<pre>{html.escape(yol.read_text(encoding='utf-8'))}</pre>")
        return sayfa("Belgeler", '<ul><li><a href="/?dosya=tarife.txt">Tarife</a></li>'
                                 '<li><a href="/?dosya=2025/rapor.txt">2025 raporu</a></li></ul>')
