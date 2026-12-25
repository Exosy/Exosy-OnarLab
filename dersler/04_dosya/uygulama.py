"""Belgeler: dosya okuma."""
import html
import os
from pathlib import Path

from onarlab.web import sayfa

BELGELER = Path(__file__).parent / "veri" / "belgeler"


class Uygulama:
    def __call__(self, istek):
        ad = istek.sorgu.get("dosya", "")
        if ad:
            yol = os.path.join(BELGELER, ad)
            if not os.path.isfile(yol):
                return sayfa("Belge bulunamadı", "", 404)
            return sayfa("Belge", f"<pre>{html.escape(Path(yol).read_text(encoding='utf-8'))}</pre>")
        return sayfa("Belgeler", '<ul><li><a href="/?dosya=tarife.txt">Tarife</a></li>'
                                 '<li><a href="/?dosya=2025/rapor.txt">2025 raporu</a></li></ul>')
