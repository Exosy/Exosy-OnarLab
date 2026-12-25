"""Derslerin kullandığı küçük web katmanı. Derslerde aranacak açık burada değil."""
import html
import secrets
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qsl, urlsplit


@dataclass
class Istek:
    yol: str
    yontem: str = "GET"
    sorgu: dict = field(default_factory=dict)
    form: dict = field(default_factory=dict)
    cerez: dict = field(default_factory=dict)
    baslik: dict = field(default_factory=dict)


@dataclass
class Yanit:
    govde: str
    durum: int = 200
    baslik: dict = field(default_factory=dict)


def sayfa(ad, icerik, durum=200):
    return Yanit(f"""<!doctype html><html lang="tr"><meta charset="utf-8"><title>{html.escape(ad)}</title>
<style>body{{font:16px/1.6 system-ui;max-width:42rem;margin:3rem auto;padding:0 1rem}}
input,select,button,textarea{{font:inherit;padding:.3rem .5rem;margin:.2rem 0}}li{{margin:.4rem 0}}</style>
<h1>{html.escape(ad)}</h1>{icerik}</html>""", durum)


def yonlendir(yol, cerez=None):
    baslik = {"Location": yol}
    if cerez:
        baslik["Set-Cookie"] = f"oturum={cerez}; HttpOnly; Path=/"
    return Yanit("", 303, baslik)


class OturumluUygulama:
    """Parolasız giriş ekranı: listeden bir kullanıcı seçilir. Oturum anahtarı rastgeledir."""

    kullanicilar = ()

    def __init__(self):
        self.oturumlar = {}

    def kim(self, istek):
        return self.oturumlar.get(istek.cerez.get("oturum"))

    def giris(self, istek):
        if istek.yontem == "POST" and istek.form.get("uye") in self.kullanicilar:
            anahtar = secrets.token_hex(16)
            self.oturumlar[anahtar] = istek.form["uye"]
            return yonlendir("/", anahtar)
        secenek = "".join(f"<option>{u}</option>" for u in self.kullanicilar)
        return sayfa("Giriş", f'<form method="post" action="/giris"><select name="uye">{secenek}</select> '
                              '<button>Gir</button></form>')

    def __call__(self, istek):
        if istek.yol == "/giris" or self.kim(istek) is None:
            return self.giris(istek)
        return self.sayfalar(istek, self.kim(istek))


def sun(uygulama, kapi):
    """Uygulamayı yalnız bu bilgisayardan erişilecek şekilde çalıştırır."""

    class Isleyici(BaseHTTPRequestHandler):
        def cevapla(self):
            adres = urlsplit(self.path)
            boy = min(int(self.headers.get("Content-Length") or 0), 1_000_000)
            form = self.rfile.read(boy).decode("utf-8", "replace")
            cerez = dict(p.strip().split("=", 1) for p in self.headers.get("Cookie", "").split(";") if "=" in p)
            istek = Istek(adres.path, self.command, dict(parse_qsl(adres.query)), dict(parse_qsl(form)),
                          cerez, {k.lower(): v for k, v in self.headers.items()})
            try:
                yanit = uygulama(istek)
            except Exception as hata:
                yanit = Yanit(f"Uygulama hata verdi: {html.escape(repr(hata))}", 500)
            veri = yanit.govde.encode()
            self.send_response(yanit.durum)
            for ad, deger in {"Content-Type": "text/html; charset=utf-8", **yanit.baslik}.items():
                self.send_header(ad, deger)
            self.send_header("Content-Length", str(len(veri)))
            self.end_headers()
            self.wfile.write(veri)

        do_GET = do_POST = cevapla

    sunucu = HTTPServer(("127.0.0.1", kapi), Isleyici)
    print(f"http://127.0.0.1:{sunucu.server_port} adresinde çalışıyor. Durdurmak için Ctrl+C.")
    try:
        sunucu.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        sunucu.server_close()
