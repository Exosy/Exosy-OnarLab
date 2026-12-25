"""Ziyaretçi defteri: ad, mesaj ve isteğe bağlı site adresi."""
import html

from onarlab.web import sayfa, yonlendir


class Uygulama:
    def __init__(self):
        self.mesajlar = [("Ayşe", "Defter açılmış, hayırlı olsun.", "")]

    def __call__(self, istek):
        if istek.yontem == "POST":
            self.mesajlar.append(tuple(istek.form.get(a, "") for a in ("ad", "mesaj", "site")))
            return yonlendir("/")
        return sayfa("Ziyaretçi defteri", "".join(self.satir(*m) for m in self.mesajlar) + """
<form method="post" action="/"><input name="ad" placeholder="Ad"><br><textarea name="mesaj"></textarea><br>
<input name="site" placeholder="https://"><br><button>Yaz</button></form>""")

    def satir(self, ad, mesaj, site):
        # Kaçışlama javascript: adresini zararsız yapmaz, bu yüzden adresin türü ayrıca denetlenir.
        guvenli = site.lower().startswith(("https://", "http://"))
        baglanti = f' (<a href="{html.escape(site)}">sitesi</a>)' if guvenli else ""
        return f"<p><b>{html.escape(ad)}</b>{baglanti}: {html.escape(mesaj)}</p>"
