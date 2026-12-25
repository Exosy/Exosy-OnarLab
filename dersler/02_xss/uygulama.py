"""Ziyaretçi defteri: ad, mesaj ve isteğe bağlı site adresi."""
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
        baglanti = f' (<a href="{site}">sitesi</a>)' if site else ""
        return f"<p><b>{ad}</b>{baglanti}: {mesaj}</p>"
