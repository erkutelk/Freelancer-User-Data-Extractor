from LICHESS.lichess_page import Lichess_Page
from CHESSTEMPO.chesstempo import ChesTempo
from UTILS import excel_utils
from UTILS import json_utils
from pathlib import Path
import os
import sys
from pathlib import Path

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(os.path.join(os.environ['USERPROFILE'], "ChessApp"))
else:
    BASE_DIR = Path(__file__).resolve().parent

BASE_DIR.mkdir(parents=True, exist_ok=True)
chesstempo_json_path = BASE_DIR / "CHESSTEMPO" / "kullanici_bilgileri.json"

EXCEL_KONUM=BASE_DIR / "KULLANICILAR.xlsx"
chesstempo_info = json_utils.json_oku(str(chesstempo_json_path))

def run_chesstempo():
    app=ChesTempo(isim=chesstempo_info['Kullanıcı İsmi'],sifre=chesstempo_info['Şifre'])
    for kullanici in excel_utils.excel_kullanicilari_oku('CHESSTEMPO',EXCEL_KONUM):
        app.kullanici_bilgileri_info(kullanici)

    # app.excel_dosyasina_aktar()
    app.close()
    return app.KULLANICI_BILGILERI



lichess_json_path = BASE_DIR / "LICHESS" / "kullanici_bilgileri.json"
lichess_info = json_utils.json_oku(str(lichess_json_path))
def lichess(baslangic='2025-10-01', bitis='2025-10-09'):
    app = Lichess_Page(lichess_info['Kullanıcı İsmi'], lichess_info['Şifre'], baslangic, bitis)
    for kullanici in excel_utils.excel_kullanicilari_oku('LICHESS',EXCEL_KONUM):
        app.run(kullanici, baslangic, bitis)

    # app.excel_dosyasina_aktar()
    app.close()
    return app.KULLANICI_BILGILERI

