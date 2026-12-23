# Arizona sınırında göçmen ölümleri ve geçişler, 2000–2024

**Geçişler azalınca ölümler de aynı oranda azalıyor mu? Hayır.** Geçişler %10 azaldığında taze ölümler yaklaşık %5 azalıyor.

![Geçiş ve taze ölüm ilişkisi](docs/img/G05_esneklik.png)

| Bulgu | Sayı |
|---|---|
| 2000–04'ten 2015–19'a yakalama | yaklaşık 8 kat azaldı |
| Aynı dönemde taze ölüm | yaklaşık 3 kat azaldı |
| 10.000 yakalama başına taze ölüm | 2,6 kat arttı |
| Taze ölümlerin haziran–ağustos payı | %54 |
| 2015–24 taze ölümlerinde üç koridorun payı | %63 (San Miguel, Nogales, Sasabe) |
| Bu üç koridorun haziran–ağustos payı | %37; takvimdeki 132 koridor–ay kutusunun yalnızca %7'si |

| Belge | İçerik |
|---|---|
| **[Proje raporu (PDF)](docs/Arizona_Proje_Raporu.pdf)** | 8 sayfa: soru, yöntem, bulgular, öneriler |
| **[Dokümantasyon](docs/DOKUMANTASYON.md)** ([PDF](docs/Arizona_Dokumantasyon.pdf)) | Rapor, yöntem açıklamaları, 22 program, veri sözlüğü, bütün sonuç tabloları |
| [Programlar](docs/PROGRAMLAR.md) | Her program ne işe yarıyor, ne buldu? |
| [Karar günlüğü](docs/KARAR_GUNLUGU.md) | 48 karar ve gerekçesi |
| [Kaynakça](docs/KAYNAKCA.md) | Veri, makale, kitap, haber ve yazılım kaynakları |
| [Sunum](sunum/) | PowerPoint dosyası |

## Veri

| Kaynak | İçerik | Kullanım |
|---|---|---|
| Humane Borders ve Pima County Office of the Medical Examiner | Kişi düzeyinde ölüm kaydı | 4.167 kayıt, mali yıl 2000–2024 |
| U.S. Customs and Border Protection (CBP) | Tucson Sektörü'nde aylık yakalama | 300 ay |

**Tucson Sektörü**, ABD Sınır Polisi'nin Arizona'daki görev bölgesidir. New Mexico sınırından Yuma ilçesine kadar 262 mil (yaklaşık 420 km) sınırı kapsar; 9 istasyonu ve yaklaşık 3.700 görevlisi vardır ([CBP](https://www.cbp.gov/border-security/along-us-borders/border-patrol-sectors/tucson-sector-arizona)).

**Yakalama, geçiş demek değildir.** Kaç kişinin geçtiği bilinmiyor. Yakalama sayısını onun yerine kullanıyoruz.

## Taze ölüm nedir?

Kayıtlardaki tarih, ölümün değil bulunmanın tarihi. 2010'da ölen biri 2015'te bulunursa 2015'e yazılıyor. Bu yüzden ölümden **en çok 1 hafta sonra** bulunanları ayırdık ve "taze ölüm" dedik: 1.641 kayıt.

Bu ayrımın ikinci bir faydası var. Ceset ne kadar erken bulunursa ölüm nedeni o kadar kolay belirleniyor.

![Bulunma süresi ve belirsiz ölüm nedeni](docs/img/G19_pmi_neden.png)

| Grup | Kayıt | Nedeni belirsiz |
|---|---|---|
| Taze ölümler | 1.641 | 68 (%4) |
| Diğer kayıtlar | 2.526 | 2.094 (%83) |

Belirsiz kayıtları **silmedik**. Toplam sayıda ve haritada duruyorlar; yalnızca zaman ve neden analizine girmiyorlar. Taze ölümler tüm ölümlerin rastgele bir örneği olmayabilir, çünkü yola yakın ölenler daha çabuk bulunuyor olabilir.

## 2016 civarında ölümler neden az?

Çünkü geçen kişi azdı. Risk ise düşmedi: 10.000 yakalama başına taze ölüm 2000'de 0,9, 2016'da 6,0.

![Dış etkenler](docs/img/G20_dis_etkenler.png)

| Dönem | Dış etken | Veride görülen |
|---|---|---|
| 2008–2012 | Meksika'dan net göç durdu; [Pew](https://www.pewresearch.org/race-and-ethnicity/2012/04/23/net-migration-from-mexico-falls-to-zero-and-perhaps-less/) bunu zayıf ABD iş piyasası, sıkı denetim ve Meksika'da düşen doğum oranıyla açıklıyor | Yakalama 318 binden 120 bine indi |
| 2013–2019 | Orta Amerikalılar daha yakın olan Güney Teksas'a yöneldi; göçün merkezi Arizona'dan oraya kaydı ([WOLA](https://www.wola.org/?p=4629)) | 2014–2019'da yakalama her yıl 100 binin altında |
| 2017 | Yeni yönetimin sert söylemi caydırmış olabilir ([WOLA](https://www.wola.org/analysis/2017s-migration-statistics-tell-us-border-security/)); kesin neden belli değil ([PBS/AP](https://www.pbs.org/newshour/politics/border-arrests-fall-to-45-year-low-but-deportations-soar-in-trumps-first-year)) | 38.657 ile 25 yılın en düşüğü |
| 2020–2023 | Title 42: yakalananlar hızla geri gönderildi, tekrar denemeler arttı. Güney Arizona'da yıllık ölüm ortalaması 133'ten 198'e çıktı, ölümler sınıra yaklaştı ([Arizona Üniversitesi](https://bmi.arizona.edu/sites/bmi.arizona.edu/files/2024-10/Arizona-One-Pager.pdf)) | Oran 2020'de 8,3 ile zirvede; sınıra medyan uzaklık 28 km |
| 2023–2024 | Sığınma arayan birçok kişi, sınır polisini bulup teslim oldu ([PBS/AP](https://www.pbs.org/newshour/politics/border-crossings-surge-in-remote-areas-as-congress-white-house-weigh-tougher-restrictions)) | Yakalama 464 bine çıktı, oran 1,5'e indi |

- **Denetim çok sıkı olduğu için mi?** Kısmen. Tucson'da görevli sayısı yüksekti, ama tek neden bu değil.
- **Sınıra yaklaşma yasağı mı vardı?** Böyle bir kurala kaynaklarda rastlamadık.
- **Geçiş yasal ya da kolay mıydı?** Hayır.

Bunlar zamanlaması uyan açıklamalar. Verimiz her etkenin payını ayrı ayrı ölçmüyor. Regresyonumuz da Title 42 için taze ölümlerde ayrı bir etki bulmadı (p = 0,42); yukarıdaki çalışma tüm ölümleri inceliyor.

## Regresyon nedir, 0,51 ne demek?

Regresyon, bir sonucu birden çok etkenle açıklayan bir formüldür. Yazın hem geçiş hem sıcaklık değişir; regresyon diğerlerini sabit tutarak her etkenin payını ayırır.

- **Girdiler:** yakalama, mevsim, yıl, Title 42
- **Sonuç:** o ayki taze ölüm sayısı
- **Tür:** negatif binom. Ölüm sayısı eksi olamaz ve aydan aya çok oynar; bu tür tam olarak böyle sayımlar içindir.

**0,51** esnekliktir: geçiş %10 azalınca taze ölüm yaklaşık %5 azalır. Tam orantılı olsaydı 1 olurdu. %95 güven aralığı 0,37–0,64.

**Sağlaması:** 2015–19'da ölümler geçişle orantılı olsaydı 48 taze ölüm beklenirdi. Esneklik 0,51 ile hesaplayınca 135 çıkıyor. Gerçekleşen 134.

![Taze ölümlerde ilişki var, tüm ölümlerde yok](docs/img/G16_iliski.png)

### Sonuç başka kurulumlarda da aynı mı?

Modeli, veriyi ve taze ölüm tanımını değiştirerek 17 deneme yaptık. Hiçbirinde esneklik 1'e ulaşmadı; her birinde %95 güven aralığının tamamı 1'in altında. Zayıf nokta: yalnızca 2000–2010 yıllarına bakınca aralık sıfırı da içeriyor.

![17 farklı kurulumda esneklik](docs/img/G23_saglamlik.png)

## Öneriler

![Koridorlar](docs/img/G06_koridor.png)

1. Su, kurtarma işareti ve arama çalışmalarında San Miguel, Nogales ve Sasabe'ye öncelik verilsin.
2. Bu çalışmalar haziran–ağustos aylarında yoğunlaşsın. İkisi birlikte, takvimin %7'sinde taze ölümlerin %37'sine ulaşıyor. Seçimde kullanmadığımız 2000–14 yıllarında da oran %38.
3. Geçişler azaldığında kaynaklar aynı hızla kesilmesin: geçiş yarıya inse taze ölüm %23 ile %36 arasında azalır.
4. Ölüm istatistikleri, bulunma süresine göre ayrı raporlansın.

## Sınırlamalar

- Yakalama, gerçek geçiş sayısı değil.
- Bulunamayan cesetler veride yok; gerçek ölüm sayısı daha yüksek.
- Yerleşime uzaklık yaklaşık; yol ve sıcaklık verisi kullanılmadı.
- Gözlemsel veriyle neden–sonuç kanıtlanamaz. Bulgular, denetimin insanları ıssız rotalara ittiği görüşüyle tutarlı, ama onu kanıtlamıyor.

## Nasıl çalıştırılır?

Python 3.10 veya üstü gerekir.

```bash
pip install -r requirements.txt
python run_all.py
```

Önce ölüm verisini indirmeniz gerekir: [data/raw/README.md](data/raw/README.md). Çalıştırmadan da sonuç tablolarına `data/processed/`, grafiklere `figures/` klasöründen bakabilirsiniz.

| Klasör | İçerik |
|---|---|
| `src/` | 22 program |
| `data/processed/` | Toplu sonuç tabloları |
| `figures/` | F1–F23 analiz grafikleri, `slides/` içinde sunum grafikleri |
| `docs/` | Rapor, dokümantasyon, program açıklamaları, karar günlüğü ve kaynakça |
| `01_`, `02_`, `03_*.ipynb` | Adım adım açıklamalı defterler |

## Gizlilik ve kaynak gösterme

Bu depoda hiçbir kişinin adı, dosya numarası veya tek tek ölüm kaydı yoktur. Ölüm verisi [Humane Borders](https://www.humaneborders.org/migrant-death-mapping) ve Pima County Office of the Medical Examiner'a aittir; kullanan herkes bu kurumları kaynak göstermelidir.
