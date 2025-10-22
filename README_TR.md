# PyQt5 Selenium Kullanıcı Verisi Çekme Aracı — Freelancer Projesi

## English Version

For the English version of this document, please see [README.md](README.md).

**Proje Türü:** Freelancer Otomasyon Aracı
**Kullanılan Teknolojiler:** Python, PyQt5, Selenium, Pandas, OpenPyXL, chromedriver-autoinstaller

---

## Proje Hakkında

Bu proje, bir freelancer müşterisi için özel olarak geliştirilmiş bir otomasyon aracıdır.
Amacı; manuel veri toplama süreçlerini ortadan kaldırarak kullanıcı verilerinin hızlı, güvenli ve düzenli bir şekilde Excel dosyalarına aktarılmasını sağlamaktır.

Kullanıcı, siteye kendi kullanıcı adı ve şifresiyle giriş yapar. Ardından bir Excel dosyasından hedef kullanıcı listesi okunur, her kullanıcıya ait bilgiler otomatik olarak çekilir ve sonuçlar yeni bir Excel dosyasına kaydedilir. PyQt5 ile geliştirilen arayüz sayesinde teknik bilgisi olmayan kullanıcılar da uygulamayı kolaylıkla kullanabilir.

> **Gizlilik Notu:** Gerçek kullanıcı verileri bu portföy projesinde paylaşılmamış olup, tüm bilgiler `"NO NAME"` olarak anonimleştirilmiştir.
> **Varsayılan Excel Konumu:** `C:\Users\<KULLANICI>\ChessApp`

---

## Özellikler

* Kullanıcı dostu arayüz (PyQt5 GUI)
* Selenium ile otomatik giriş
* Excel dosyasından hedef kullanıcı listesini okuma
* Toplanan verilerin yeni Excel dosyasına kaydedilmesi
* Her kullanıcı için işlem durumunun (başarılı veya hata) görüntülenmesi
* `chromedriver_autoinstaller` ile otomatik ChromeDriver yönetimi
* Varsayılan dosya konumu veya kullanıcı tarafından belirlenen özel konum desteği

---

## Kullanılan Teknolojiler

* **Python 3.8+**
* **PyQt5** — Masaüstü GUI geliştirme
* **Selenium** — Tarayıcı otomasyonu
* **pandas** & **openpyxl** — Excel veri işlemleri
* **chromedriver-autoinstaller** — ChromeDriver’ın otomatik kurulumu

---

## Uygulama Arayüzü

Aşağıda uygulamanın arayüzüne ait örnek ekran görüntüleri yer almaktadır:


