from PyQt5 import QtWidgets
import sys
from PyQt5.QtWidgets import QFileDialog
from pathlib import Path
import json
import logging
import sys
import os
from pathlib import Path
from PyQt5.QtCore import QDate

# Yardımcı Dosyalar
from UTILS import excel_utils
from UTILS import json_utils

# Tasarım Dosyaları
from UI.chesstempo_update import Ui_Form as chesstempo_app
from UI.lichess_sifre_guncelle import Ui_Form as lichess_app
from UI.app_tasarim import Ui_MainWindow


if getattr(sys, 'frozen', False):
    BASE_DIR = Path(os.path.join(os.environ['USERPROFILE'], "ChessApp"))
    #Klasörü otomatik bir şekilde c/kullanıcı altında klasör oluşturuyor
else:
    BASE_DIR = Path(__file__).resolve().parent

BASE_DIR.mkdir(parents=True, exist_ok=True)
CHESSTEMPO_JSON_PATH = BASE_DIR / "CHESSTEMPO" / "kullanici_bilgileri.json"
LICHESS_JSON_PATH = BASE_DIR / "LICHESS" / "kullanici_bilgileri.json"
EXCEL_DOSYA_YOLU = BASE_DIR / "KULLANICILAR.xlsx"

LOG_DOSYASI = BASE_DIR / "app.log"
logger = logging.getLogger("ChessAppLogger")
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(LOG_DOSYASI, encoding="utf-8")
console_handler = logging.StreamHandler()

formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(console_handler)

def service_run(start, end):
    try:
        import service
        bilgiler = []
        run_chesstempo_result = service.run_chesstempo()
        lichess_result = service.lichess(start, end)

        for _lichess, _chesstempo,_kullanici_isim in zip(lichess_result, run_chesstempo_result,excel_utils.excel_kullanicilari_oku('KULLANICI ISIM',service.EXCEL_KONUM)):
            data = {
                'Kullanıcı': _kullanici_isim,
                'Aylık Soru Sayısı': int(_chesstempo['AYLIK SORU SAYISI']),
                'Doğru Cevap Yüzdesi': float(_chesstempo['AYLIK CEVAP YUZDESİ'].replace('%','')),
                'CT Gün Sayısı': None,
                'Standart CT Puanı': float(_chesstempo['STANDART CT PUAN']),
                'Lichess Rapid Puanı': float(_lichess['LICHES RAPID PUANI']),
                'Rapid Oyun Sayısı': int(_lichess['RAPID OYUN SAYISI']),
            }
            bilgiler.append(data)
        excel_dosyasina_aktar(bilgiler)
        logger.info("Servis başarıyla çalıştı ve veriler işlendi")
    except Exception as e:
        deger = Main()
        deger.dialog_mesaj('Hata', f'Servis çalışırken hata meydana geldi: {e}')
        logger.error("Servis çalışırken hata meydana geldi", exc_info=True)

def excel_dosyasina_aktar(deger):
    try:
        options = QFileDialog.Options()
        dosya_yolu, _ = QFileDialog.getSaveFileName(
            None, 
            "Excel Dosyası Kaydet", 
            "",
            "Excel Files (*.xlsx);;All Files (*)", 
            options=options
        )
        if dosya_yolu:
            excel_utils._yaz(deger, dosya_yolu)
            logger.info(f"Veriler Excel dosyasına kaydedildi: {dosya_yolu}")
        else:
            logger.warning("İşlem iptal edildi. Dosya kaydedilmedi.")
    except Exception as e:
        logger.error("Excel Dosyasına aktarılırken hata meydana geldi", exc_info=True)

class Main(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.setText('Başlat')
        self.ui.label.setText('Kuantum Antrenman Takip Sistemi')
        self.ui.label.adjustSize()
        self.ui.label.setStyleSheet("font-size: 20px;")
        self.setWindowTitle('Kuantum Antrenman Takip Sistemi')
        

        # DateEdit input girişlerinin varsayılan olarak bir tarihi göstermesi
        self.ui.dateEdit.setDate(QDate(2025, 1, 1))
        self.ui.dateEdit_2.setDate(QDate(2025, 1, 1))

        self._setup_signal()

    def _setup_signal(self):
        self.ui.pushButton.clicked.connect(self.baslat)
        self.ui.chessapp_btn.triggered.connect(self.CHESSTEMPO_SAYFASI_AC)
        self.ui.chessapp_btn.setText('Chesstempo Şifre Güncelle')
        self.ui.lichess_btn.triggered.connect(self.LICHESS_SAYFASI_AC)
        self.ui.pushButton_2.clicked.connect(self.excel_format)

    def CHESSTEMPO_SAYFASI_AC(self):
        try:
            CHESSTEMPO = self.widget_ac(chesstempo_app, CHESSTEMPO_JSON_PATH)
            CHESSTEMPO.pushButton.setText('Kaydet')
            CHESSTEMPO.label.setText('CHESSTEMPO')
            logger.info("Chesstempo sayfası açıldı")
        except Exception as e:
            logger.error("Chesstempo sayfası açılırken hata meydana geldi", exc_info=True)

    def LICHESS_SAYFASI_AC(self):
        try:
            LICHESSAPP = self.widget_ac(lichess_app, LICHESS_JSON_PATH)
            LICHESSAPP.pushButton.setText('Kaydet')
            LICHESSAPP.label.setText('LİCHESS')
            logger.info("Lichess sayfası açıldı")
        except Exception as e:
            logger.error(f"Lichess sayfası açılırken hata meydana geldi{e}", exc_info=True)

    def baslat(self):
        if self.excel_dosyasi_kontrol()==True:
            try:
                start, end = self.kullaniciTarihGiris()
                service_run(start=start, end=end)
                self.dialog_mesaj(text_title='İşlem Tamamlandı', text_desciripton='Tüm veriler başarıyla işlendi ve Excel dosyasına kaydedildi.')
                logger.info(f"Servis başlatıldı ve başarıyla tamamlandı")
            except Exception as e:
                self.dialog_mesaj(text_title='Başarısız', text_desciripton='Veriler alınırken hata meydana geldi')
                logger.error(f"Servis çalıştırılırken hata meydana geldi{e}", exc_info=True)

    def dialog_mesaj(self, text_title, text_desciripton):
        '''Buttona basıldıktan sonra gelen bilgi pencereleri'''
        try:
            from PyQt5.QtWidgets import QMessageBox
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Information)
            msg.setWindowTitle(text_title)
            msg.setText(text_desciripton)
            msg.setStandardButtons(QMessageBox.Ok)
            msg.exec_()
        except Exception as e:
            logger.error(f"Dialog mesaj gösterilirken hata oluştu{e}", exc_info=True)

    def excel_format(self):
        excell_doya_format = {'KULLANICI ISIM':[],'CHESSTEMPO': [], 'LICHESS': []}
        try:
            if EXCEL_DOSYA_YOLU.exists():
                self.dialog_mesaj('Bilgilendirme', f'Excell dosyası olduğundan dosya oluşturulmadı\n{EXCEL_DOSYA_YOLU}')
                logger.info(f"Excel dosyası zaten mevcut: {EXCEL_DOSYA_YOLU}")
            else:
                excel_utils._yaz(excell_doya_format, EXCEL_DOSYA_YOLU)
                self.dialog_mesaj('Başarılı', f'Excell Dosyası oluşturuldu konum:\n"{EXCEL_DOSYA_YOLU}"')
                logger.info(f"Excel dosyası oluşturuldu: {EXCEL_DOSYA_YOLU}")
        except Exception as e:
            logger.error(f"Excel formatı oluşturulurken hata meydana geldi{e}", exc_info=True)

    def kullaniciTarihGiris(self):
        try:
            start = self.ui.dateEdit.text()
            end = self.ui.dateEdit_2.text()
            return start, end
        except Exception as e:
            logger.error(f"Tarih bilgisi alınırken hata meydana geldi{e}", exc_info=True)
            return None, None

    def json_kaydet(self, dosya=None):
        try:
            data = {
                "Kullanıcı İsmi": self.ui_form.lineEdit.text(),
                "Şifre": self.ui_form.lineEdit_2.text()
            }
            with open(dosya, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            logger.info(f"JSON dosyası kaydedildi: {dosya}")
        except Exception as e:
            logger.error(f"JSON kaydetme sırasında hata meydana geldi{e}", exc_info=True)

    def widget_ac(self, modul, json_dosya_path):
        try:
            self.deger_widget = QtWidgets.QWidget()
            self.ui_form = modul()
            self.ui_form.setupUi(self.deger_widget)
            veri = json_utils.json_oku(json_dosya_path)
            self.ui_form.lineEdit.setText(veri['Kullanıcı İsmi'])
            self.ui_form.lineEdit_2.setText(veri['Şifre'])
            self.ui_form.pushButton.clicked.connect(lambda: self.json_kaydet(json_dosya_path))
            self.deger_widget.show()
            logger.info(f"{modul.__name__} widget açıldı")
            return self.ui_form
        except Exception as e:
            logger.error(f"Widget açılırken hata meydana geldi{e}", exc_info=True)

    def excel_dosyasi_kontrol(self):
        if EXCEL_DOSYA_YOLU.exists():
            return True
        else:
            self.dialog_mesaj(
                'Bilgilendirme',
                'Lütfen programı çalıştırmadan önce, kullanıcı bilgilerini programın oluşturduğu Excel dosyası formatına uygun şekilde giriniz.'
            )
            return False

def dosya_olustur(klasor, dosya):
    try:
        KONUM = BASE_DIR / klasor / dosya 
        KONUM.parent.mkdir(parents=True, exist_ok=True)
        if not KONUM.exists():
            default_data = {"Kullanıcı İsmi": "", "Şifre": ""}
            with open(KONUM, "w", encoding="utf-8") as f:
                json.dump(default_data, f, ensure_ascii=False, indent=4)
            logger.info(f"Dosya oluşturuldu: {KONUM}")
    except Exception as e:
        logger.error(f"Dosya oluşturulurken hata meydana geldi{e}", exc_info=True)


KULLANICI_CHEST_OLUSTUR = dosya_olustur('CHESSTEMPO', 'kullanici_bilgileri.json')
KULLANICI_LICHESS_OLUSTUR = dosya_olustur('LICHESS', 'kullanici_bilgileri.json')

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Main()
    window.show()
    logger.info("Uygulama başlatıldı")
    sys.exit(app.exec_())
