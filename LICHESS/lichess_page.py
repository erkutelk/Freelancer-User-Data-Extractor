import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from page_object import PageObjectModel
from LICHESS.lichess_login import LichessLogin
import requests

class Lichess_Page(PageObjectModel):
    KULLANICI_BILGILERI=[]
    OYNANAN_OYUN='.search__status>strong'

    def __init__(self, isim, sifre,baslangic,bitis,url='https://lichess.org/login?referrer=/'):
        super().__init__(url)
        self.isim = isim
        self.sifre = sifre
        self.baslangic=baslangic
        self.bitis=bitis

        login_page = LichessLogin(self.driver, self.isim, self.sifre)
        login_page.login()

    def run(self,kullanici,start,end):
        var_mi=self.site_durum_kontrol(f'https://lichess.org/@/{kullanici}')
        if var_mi==200:
            self.kullanici_sayfasina_gec(kullanici)
            data={
                'KULLANICI':kullanici,
                'TARIH-START':start,
                'TARIH-END':end,
                'LICHES RAPID PUANI':self.rapid_puanini_cek(kullanici),
                'RAPID OYUN SAYISI':self.oynanan_oyun_sayisi()
                }
            self.KULLANICI_BILGILERI.append(data)
        elif var_mi==404:
            print(f'{kullanici} Kullanıcısı hata verdi kontrol etti')


    def kullanici_sayfasina_gec(self,kullanici):
        self.siteGiris(f'https://lichess.org/@/{kullanici}/search?dateMin={self.baslangic}&dateMax={self.bitis}&turnsMin=10&turnsMax=300&perf=6&mode=1&hasAi=0&players.a={kullanici}&sort.field=d&sort.order=desc')

    def oynanan_oyun_sayisi(self):
        try:
            text = self.text_al(self.OYNANAN_OYUN)
            text = text.replace(' oyun bulundu', '').strip()
            return int(text) if text.isdigit() else 0
        except Exception:
            return 0

    
    def kullanici_dogru(self,kullanici):
        try:
            r=self.site_durum_kontrol(f'https://lichess.org/@/{kullanici}/')
            if r==200:
                return 200
            elif r==404:
                print((f'{kullanici} ismini kontrol edin'))
        
        except Exception as e:
            print('Hata meydan geldi',e)
            

    def rapid_puanini_cek(self,kullanici):
        try:
            '''Rapid Puanını Alabilmek İçin Bunu Kullanıyoruz'''
            user_url = f"https://lichess.org/api/user/{kullanici}"
            user_resp = requests.get(user_url,timeout=10)
            if user_resp.status_code != 200:
                print("Hata (rating isteği):", user_resp.status_code)
                exit()
            user_data = user_resp.json()
            rapid_rating = user_data["perfs"]["rapid"]["rating"]
            return rapid_rating
        except:
            return 0
    
    def excel_dosyasina_aktar(self):
        try:
            import pandas as pd
            pd.DataFrame(self.KULLANICI_BILGILERI).to_excel('LINCHESS_BIGILEr.xlsx', index=False)
            print("🟩 Veriler doğrudan Excel dosyasına kaydedildi.")
        except:
            print('🟥 Excel Dosyasına Aktarılırken Hata Meydana Geldi...')

