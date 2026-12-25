import io
import re
import socket
import subprocess
import sys
import time
import unittest
import urllib.error
import urllib.request
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK))

import onar  # noqa: E402
from onarlab.denetim import dersler  # noqa: E402


def calistir(*girdi):
    cikti = io.StringIO()
    with redirect_stdout(cikti), redirect_stderr(cikti):
        kod = onar.main(list(girdi))
    return kod, cikti.getvalue()


class Dersler(unittest.TestCase):
    def test_acik_hal_calisiyor_ama_her_saldiriya_acik(self):
        for ders in dersler():
            for s in ders.denetle("uygulama.py"):
                with self.subTest(ders=ders.no, kontrol=s.ad):
                    self.assertEqual(s.gecti, s.tur == "kullanım", s.mesaj)

    def test_cozum_her_kontrolden_geciyor(self):
        for ders in dersler():
            for s in ders.denetle("cozum.py"):
                with self.subTest(ders=ders.no, kontrol=s.ad):
                    self.assertTrue(s.gecti, s.mesaj)

    def test_dersler_tam(self):
        hepsi = dersler()
        self.assertEqual([d.no for d in hepsi], list(range(1, 11)))
        for ders in hepsi:
            with self.subTest(ders.no):
                self.assertEqual(re.findall("^## (.*)", ders.metin, re.M), ["Dene", "İpucu", "Kaynak"])
                self.assertNotIn(ders.ipucu, ders.ipucusuz)
                self.assertIn("## Kaynak", ders.ipucusuz)
                turler = [s.tur for s in ders.denetle()]
                self.assertIn("kullanım", turler)
                self.assertGreaterEqual(turler.count("saldırı"), 2)


class Komutlar(unittest.TestCase):
    def test_liste_oku_ipucu(self):
        self.assertIn("0/10 onarıldı", calistir()[1])
        self.assertIn("UNION", calistir("oku", "1")[1])
        self.assertIn("ayrı bir parametre", calistir("ipucu", "1")[1])

    def test_kontrol_sonucu(self):
        kod, cikti = calistir("kontrol", "3")
        self.assertEqual(kod, 1)
        self.assertIn("dersler/03_yetki/uygulama.py", cikti)

    def test_olmayan_ders(self):
        for girdi in (["kontrol"], ["kontrol", "11"]):
            self.assertEqual(calistir(*girdi)[0], 2)

    def test_baslat_yalniz_bu_bilgisayardan_acilir(self):
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            kapi = s.getsockname()[1]
        surec = subprocess.Popen([sys.executable, str(KOK / "onar.py"), "baslat", "2", "--kapi", str(kapi)],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            for _ in range(50):
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{kapi}/", timeout=2) as yanit:
                        self.assertIn("Ziyaretçi defteri", yanit.read().decode())
                    break
                except urllib.error.URLError:
                    time.sleep(0.1)
            else:
                self.fail("sunucu açılmadı")
        finally:
            surec.terminate()
            surec.wait()
        self.assertIn('HTTPServer(("127.0.0.1", kapi)', (KOK / "onarlab" / "web.py").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
