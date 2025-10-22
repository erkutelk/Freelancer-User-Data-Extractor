import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from page_object import PageObjectModel
from time import sleep
# from chesstempo_login import Login
from CHESSTEMPO.chesstempo_login import Login

class ChesTempo(PageObjectModel):
    KULLANICI_BILGILERI=[]
    HATA_VEREN_KULLANICILAR=[]

    STANDART_CT_PUANI='span.ct-stats-panel-info-value'
    AYLIK_CEVAP_YUZDESI='.ct-monthly-calendar-view-header>div>span'
    AYLIK_SORU_SAYISI='.ct-monthly-calendar-view-header>div'

    def __init__(self,isim,sifre,url='https://chesstempo.com/'):
        super().__init__(url)
        self.isim=isim
        self.sifre=sifre
        login = Login(self.driver)
        login.login(self.isim, self.sifre)



    def kullanici_bilgileri_info(self,kullanici):
        deger=self.kullanici_hata_kontrol(kullanici)
        if deger==True:
            try:
                self.activity_stats(kullanici)
                data={'KULLANICI':kullanici,
                    'AYLIK SORU SAYISI':self.aylik_soru_sayısı(kullanici),
                    'AYLIK CEVAP YUZDESİ' :self.aylik_cevap_yuzdesi(kullanici),
                    'STANDART CT PUAN':self.satandart_ct_puan(kullanici),
                    }
                
                self.KULLANICI_BILGILERI.append(data)
            except Exception as e:
                print(e,'Hata meydana geldi')
        else:
            print(f'{kullanici}Kullanıcısında hata mevcut ismi kontrol et')

    
    def activity_stats(self,kullanici):
            self.siteGiris(f'https://chesstempo.com/stats/{kullanici}/')
        
    def kullanici_hata_kontrol(self,kullanici):
            r=self.site_durum_kontrol(f'https://chesstempo.com/stats/{kullanici}/')
            if r == 200:
                return True
            else:
                print(f'{kullanici} ismini kontrol edin')
                exit()

    def satandart_ct_puan(self,kullanici):
        try:
            deger=self.text_al(self.STANDART_CT_PUANI)
            return deger
        except:
            self.HATA_VEREN_KULLANICILAR.append(kullanici)
            return '0'


    def aylik_cevap_yuzdesi(self,kullanici):
        import re
        try:
            deger=self.text_al(self.AYLIK_SORU_SAYISI)
            value_text=re.search(r'(\d+%)', deger)
            if value_text:
                yuzde = value_text.group(1)
                return yuzde
        except:
            self.HATA_VEREN_KULLANICILAR.append(kullanici)
            return '0'

    def aylik_soru_sayısı(self, kullanici, retries=3, wait=2):
        import re, time
        for _ in range(retries):
            try:
                deger = self.text_al(self.AYLIK_SORU_SAYISI)
                if deger.strip() != "":
                    match = re.search(r'(\d+)/(\d+)', deger)
                    if match:
                        return match.group(2)
            except Exception as e:
                pass
            time.sleep(wait)  # elementin yüklenmesini bekle
        self.HATA_VEREN_KULLANICILAR.append(kullanici)
        return '0'
        
    def excel_dosyasina_aktar(self):
        try:
            import pandas as pd
            pd.DataFrame(self.KULLANICI_BILGILERI).to_excel('USER_INFO_CHESSTEMPO.xlsx', index=False)
            print("🟩 Veriler doğrudan Excel dosyasına kaydedildi.")
        except:
            print('🟥 Excel Dosyasına Aktarılırken Hata Meydana Geldi...')
    