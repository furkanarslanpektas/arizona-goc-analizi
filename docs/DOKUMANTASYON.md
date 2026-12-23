# Daha Az Geçiş, Daha Az Ölüm mü?

**Araştırma raporu ve teknik dokümantasyon.** Furkan Arslan Pektaş, Kaan Efe Kaptan. Piri Reis Üniversitesi MYO, BIP2039 Veri Analitiği, Aralık 2026. PDF sürümü: [Arizona_Dokumantasyon.pdf](Arizona_Dokumantasyon.pdf)

# Bu belge hakkında

Bu belge iki kısımdan oluşur. **Kısım I**, projenin 8 sayfalık araştırma raporudur: soru, yöntem, bulgular ve öneriler. **Kısım II**, aynı çalışmanın teknik dokümantasyonudur: verinin yapısı, her yöntemin tanımı ve seçilme nedeni, 22 programın ayrıntılı açıklaması, kalite kontrolleri ve bütün sonuç tabloları.

| Aradığınız                               | Bakacağınız yer                |
|:-----------------------------------------|:-------------------------------|
| Projenin sonucu                          | Kısım I, özellikle Özet ve 3.2 |
| “Bu yöntemi neden seçtiniz?”             | Kısım II, 4. bölüm             |
| “Bu program ne yapıyor?”                 | Kısım II, 5. bölüm             |
| Projeyi kendi bilgisayarında çalıştırmak | Kısım II, 2. bölüm             |
| Bir sütunun ya da dosyanın anlamı        | Kısım II, 3. bölüm             |
| Bir terimin anlamı                       | Kısım II, 10. bölüm            |

**Tablo 1.** Okuma rehberi

**Yazım kuralları.** Yıllar mali yıldır: ekimde başlar, eylülde biter; 2000 mali yılı Ekim 1999–Eylül 2000’dir. “Yakalama”, sınır polisinin kaydettiği kişi sayısıdır ve geçişin yaklaşık ölçüsü olarak kullanılır. “Koridor”, sunumda “bölge” olarak geçen, Humane Borders’ın tanımladığı geçiş alanıdır. Karar numaraları (K-001 gibi) karar günlüğüne gönderme yapar.

# KISIM I – Araştırma raporu

## Özet

Sınırı geçenlerin sayısı azaldığında çöldeki ölümler de aynı oranda azalır mı? Bu çalışmada Arizona’daki göçmen ölümlerine ait 4.167 kayıt ile ABD Sınır Polisi’nin Tucson Sektörü’ndeki 300 aylık yakalama sayısı birleştirildi (mali yıl 2000–2024). Ölüm kayıtlarındaki tarihin ölümün değil, bulunmanın tarihi olduğu saptandı. Bu nedenle zaman analizi, ölümünden en çok bir hafta sonra bulunan 1.641 kişiyle (“taze ölüm”) yapıldı. Yıllık yakalama ile taze ölüm arasında güçlü bir sıra ilişkisi bulundu (ρ = 0,71; p \< 0,001). Negatif binom regresyonda esneklik 0,51’dir (%95 güven aralığı 0,37–0,64): geçiş %10 azaldığında taze ölüm yaklaşık %5 azalmaktadır. Sonuç, denenen 17 farklı kurulumda da 1’in altında kaldı. Taze ölümlerin %54’ü yaz aylarında, son on yılda %63’ü üç bölgededir. Veri gözlemsel olduğu için bulgular ilişkiyi gösterir, nedeni kanıtlamaz.

**Anahtar kelimeler:** göçmen ölümleri, Arizona, sınır geçişi, eksik veri, negatif binom regresyon, esneklik

## 1. Giriş

ABD–Meksika sınırında ölümlerin geçiş sayısıyla nasıl değiştiği uzun süredir tartışılıyor. Yaygın beklenti, daha az geçişin daha az ölüm getireceği yönünde. Karşı görüş olan **huni etkisi**, kolay yollar kapandığında insanların daha ıssız ve tehlikeli rotalara yöneldiğini savunuyor. Cornelius, denetim stratejisinin istenmeyen sonuçları arasında ölümlerdeki artışı sayar [\[1\]](#ref-cornelius2001). Chambers ve arkadaşları güney Arizona’da gözetleme teknolojisinin yeri, kullanılan rotalar ve kalıntıların bulunduğu yerler arasında anlamlı bir ilişki bildirmiştir [\[2\]](#ref-chambers2021). Bansak ve arkadaşları, sınır çitlerinden sonra bazı geçişlerin daha tehlikeli kesimlere kaydığına işaret eder [\[3\]](#ref-bansak2022), [\[4\]](#ref-bansak2024).

Bu çalışma iki görüşten birini savunmaz; ikisini de veriyle sınar. Araştırma sorusu şudur: **Geçiş azaldığında ölüm aynı oranda azalıyor mu?** Dört yokluk hipotezi (H0) kuruldu ve anlamlılık düzeyi 0,05 alındı: yakalama ile ölüm arasında ilişki yoktur (H1); ölüm yerlerinin uzaklığı dönemler arasında aynıdır (H2); iskelet kalıntısı ve koruma alanı payı dönemden bağımsızdır (H3); geçiş sabitken ölüm yıldan yıla değişmez (H4).

## 2. Veri ve yöntem

#### 2.1 Veri kaynakları

Ölüm verisi, Humane Borders ile Pima County Adli Tıp Ofisi’nin ortak veri tabanından alındı [\[5\]](#ref-ogis). Her satır bir kişidir. ABD Sayıştayı, Sınır Polisi’nin ölüm verisini eksik topladığını saptadığı için [\[6\]](#ref-gao2022) adli tıp kaydı tercih edildi. Geçişin yaklaşık ölçüsü olarak Tucson Sektörü’ndeki aylık yakalama sayısı kullanıldı: 2000–2020 için CBP’nin PDF tabloları [\[7\]](#ref-cbppdf), 2021–2024 için aynı verinin açık bir kopyası [\[8\]](#ref-tidytuesday). İki kaynak, ortak yıl olan 2020’nin 12 ayında da aynı sayıyı veriyor.

| Veri           | Birim | Ham   | Analizde | Kapsam                               |
|:---------------|:------|:------|:---------|:-------------------------------------|
| Ölüm kayıtları | Kişi  | 4.527 | 4.167    | Mali yıl 2000–2024                   |
| Taze ölüm      | Kişi  | –     | 1.641    | Ölümden en çok 1 hafta sonra bulunan |
| Yakalama       | Ay    | 300   | 300      | Ekim 1999 – Eylül 2024               |

**Tablo 2.** Kullanılan veri

#### 2.2 Tarih sorunu ve “taze ölüm”

Kayıttaki tarih kişinin öldüğü gün değil, bulunduğu gündür. 2010’da ölen biri 2015’te bulunursa 2015’e yazılır. Bunun sonucu bozup bozmadığını görmek için sonuçlara bakmadan önce dört ölçüt yazıldı. İki ölçüt karşılanmadı: yakalama başına ölüm artışı tüm kayıtlarda 8,4 kat, yeni bulunanlarda 2,6 kat çıktı. Ölçütü gevşetmek yerine yöntem değiştirildi. Zamanla ilgili bütün sonuçlar taze ölümlere dayanır; diğer kayıtlar silinmedi, toplam sayılarda ve haritalarda tutuldu.

#### 2.3 Ön işleme

- **Tutarsızlık:** Büyük–küçük harf farkları giderildi; 99 yaş kodu “bilinmiyor” yapıldı.
- **Eksik değer:** Yaş, kayıtların %36’sında yok. Eksiklik rastgele değil: kimliği belirlenemeyenlerin %98,6’sında, belirlenenlerin %2,5’inde yaş eksik. Bilinen yaşlar gizlenip dört yöntemle dolduruldu; hata 8,3–8,5 yıl çıktı. Yaş doldurulmadı, “bilinmiyor” olarak tutuldu [\[9\]](#ref-little2019).
- **Dağılım:** Shapiro–Wilk ve D’Agostino testleri hiçbir değişkenin normal dağılmadığını gösterdi. Bu yüzden medyan, Robust ölçekleme ve sıraya dayalı testler seçildi.
- **Uç değer:** IQR, Z-score ve Robust Z karşılaştırıldı; her ay ayrıca kendi takvim ayıyla kıyaslandı. Gerçek olaylar silinmedi, sonuca etkileri sınandı.
- **Yeni değişkenler:** sınıra ve en yakın yerleşime uzaklık, mevsim (sinüs–kosinüs), dönem.

#### 2.4 Analiz

İlişki, Spearman sıra korelasyonuyla ölçüldü [\[10\]](#ref-spearman1904). Dönem karşılaştırmalarında Kruskal–Wallis ve ki-kare kullanıldı [\[11\]](#ref-kruskal1952), [\[12\]](#ref-cramer1946). Etki büyüklüğü için aylık taze ölüm sayısı negatif binom regresyonla modellendi [\[13\]](#ref-cameron2013):

$$\ln \mathrm{E}[y_t] = \beta_0 + \beta_1 \ln(x_t) + \beta_2 t + \beta_3 \sin\frac{2\pi a_t}{12} + \beta_4 \cos\frac{2\pi a_t}{12} + \beta_5\, T42_t$$

Burada $y_t$ taze ölüm, $x_t$ yakalama, $t$ yıl cinsinden zaman, $a_t$ takvim ayı, $T42_t$ Title 42 dönemi göstergesidir. $\beta_1$ esnekliktir: 1 olması, ölümün geçişle aynı oranda değiştiği anlamına gelir. Ardışık ayların bağımlılığı nedeniyle Newey–West standart hataları kullanıldı (12 ay) [\[14\]](#ref-newey1987). Hesaplar Python ile yapıldı [\[15\]](#ref-pandas), [\[16\]](#ref-scipy), [\[17\]](#ref-statsmodels), [\[18\]](#ref-sklearn).

## 3. Bulgular

#### 3.1 İlişki yalnızca güvenilir tarihlerde görünüyor

Bütün kayıtlarla bakıldığında yıllık yakalama ile ölüm arasında ilişki görünmüyor (ρ = 0,14; p = 0,49). Yalnızca taze ölümlere bakıldığında güçlü bir ilişki ortaya çıkıyor (ρ = 0,71; p \< 0,001; Şekil 1). 2000–04 ile 2015–19 arasında yakalama yaklaşık 8 kat, taze ölüm yaklaşık 3 kat azaldı. Aynı dönemde bütün ölümler 636’dan 710’a çıktı; artışın kaynağı, geç bulunan eski kalıntılardır.

![Şekil 1. Yıllık yakalama ile taze ölümler (sol) ve bütün ölümler (sağ).](../figures/slides/G16_iliski.png)

**Şekil 1.** *Yıllık yakalama ile taze ölümler (sol) ve bütün ölümler (sağ).*

|     | Karşılaştırma                                | Sonuç                                        | Karar            |
|:----|:---------------------------------------------|:---------------------------------------------|:-----------------|
| H1  | Yıllık yakalama – taze ölüm                  | ρ = 0,71; p \< 0,001                         | H0 reddedildi    |
| H2  | Sınıra ve yerleşime medyan uzaklık, üç dönem | 42 → 34 → 28 km; 19 → 25 → 23 km; p \< 0,001 | H0 reddedildi    |
| H3  | İskelet ve koruma alanı payı, üç dönem       | %22 → %43 → %40; %11 → %28 → %21; V ≈ 0,20   | H0 reddedildi    |
| H4  | Geçiş sabitken taze ölümde yıllık değişim    | ≈ %0; p = 0,97                               | H0 reddedilemedi |

**Tablo 3.** Hipotez testleri

#### 3.2 Ana sonuç: esneklik 0,51

Geçiş %10 azaldığında taze ölüm yaklaşık %5 azalıyor. Güven aralığı 0,37–0,64 olduğundan “aynı oranda azalır” görüşü (esneklik = 1) reddedilir (z = −7,2). Title 42 döneminin ayrı bir etkisi bulunmadı (p = 0,42). Sağlama olarak, 2000–04’teki oran sürseydi 2015–19’da 48 taze ölüm beklenirdi. Esneklik 0,51 ile hesap 135 verir; gerçekleşen 134’tür.

![Şekil 2. Yıllık yakalama ve taze ölüm, logaritmik eksenlerde. Noktalı çizgi orantılı azalmayı gösterir.](../figures/slides/G05_esneklik.png)

**Şekil 2.** *Yıllık yakalama ve taze ölüm, logaritmik eksenlerde. Noktalı çizgi orantılı azalmayı gösterir.*

**Sonuç sınandı.** Model türü, veri aralığı ve taze ölüm tanımı değiştirilerek 17 ek kurulum denendi (Şekil 3); hepsinde %95 güven aralığının tamamı 1’in altında kaldı (nokta tahminleri 0,32–0,55). Zayıf nokta, yalnızca 2000–2010 yılları alındığında aralığın sıfırı da içermesidir. Aynı titizlik bir bulguyu eledi: bütün ölümlerdeki “yılda %2 artış”, düzeltilmiş standart hatayla anlamlılığını yitirdi (p = 0,055).

![Şekil 3. Esnekliğin 17 ek kurulumdaki değeri. Çizgi %95 güven aralığını, noktalı çizgi orantılı değişimi gösterir.](../figures/slides/G23_saglamlik.png)

**Şekil 3.** *Esnekliğin 17 ek kurulumdaki değeri. Çizgi %95 güven aralığını, noktalı çizgi orantılı değişimi gösterir.*

#### 3.3 Nerede ve ne zaman?

Taze ölümlerin %54’ü haziran, temmuz ve ağustostadır. Soğuktan ölen 66 kişinin 50’si ise aralık–mart arasındadır (Şekil 4).

![Şekil 4. Takvim ayına ve nedene göre taze ölümler, 2000–2024 toplamı.](../figures/slides/G02_mevsim.png)

**Şekil 4.** *Takvim ayına ve nedene göre taze ölümler, 2000–2024 toplamı.*

2015–2024’te San Miguel, Nogales ve Sasabe taze ölümlerin %63’ünü oluşturur (Şekil 5). Bu üç bölgenin yalnızca yaz ayları %37’dir; seçimde kullanılmayan 2000–14 yıllarında da oran %38 çıkmıştır.

![Şekil 5. Bölgelere (koridorlara) göre taze ölüm payı, 2015–2024, n = 475.](../figures/slides/G06_koridor.png)

**Şekil 5.** *Bölgelere (koridorlara) göre taze ölüm payı, 2015–2024, n = 475.*

#### 3.4 Tahmin ve sınıflandırma

Model 2000–2019 ile kuruldu, görmediği 2020–2024 ile sınandı. Beş yılın toplamını 338 tahmin etti; gerçek 343’tür. Aylık ortalama hata 2,98, basit mevsim ortalamasında 3,10’dur; üstünlük küçüktür ve yıl yıl hata 9–22 kişidir. Ölümün sıcaktan olup olmadığını ayırmada dört algoritma (dengeli doğruluk %71–%74), “mayıs–eylül ise sıcaktan” kuralını (%78) geçemedi. Bilginin çoğu mevsimdedir.

## 4. Tartışma

Bulgular huni etkisiyle tutarlıdır: geçiş azaldıkça yakalama başına taze ölüm artmıştır. Ancak tek açıklama bu değildir. Yakalanmadan geçenlerin oranı arttıysa yakalama sayısı geçişi eksik ölçer ve aynı sonuç çıkar. Verimiz bu iki açıklamayı ayıramaz.

Dış etkenler de rol oynadı. Meksika’dan net göç 2012’ye gelindiğinde durmuştu [\[19\]](#ref-pew2012); Orta Amerikalıların geçişi Teksas’a kaydı [\[20\]](#ref-wolatexas). Title 42 döneminde güney Arizona’da yıllık ortalama ölümün 133’ten 198’e çıktığı bildirilmiştir [\[21\]](#ref-martinez2024), [\[22\]](#ref-bmi2024). Bu çalışma bütün ölümleri, bizim modelimiz taze ölümleri ölçtüğü için sonuçlar doğrudan karşılaştırılamaz. Nedensellik, Hill’in ölçütleriyle değerlendirildi [\[23\]](#ref-hill1965): ilişkinin gücü ve tutarlılığı yüksek, zamansallık ve deney kanıtı zayıftır.

## 5. Sınırlamalar ve etik

- Yakalama gerçek geçiş sayısı değildir; yakalanmadan geçenler bilinmiyor.
- Hiç bulunamayan insanlar veride yok. Gerçek ölüm sayısı daha yüksektir.
- Taze ölümler rastgele bir örneklem olmayabilir; yola yakın ölenler daha çabuk bulunuyor olabilir.
- Sıcaklık ve yol verisi kullanılamadı; yerleşime uzaklık yaklaşıktır.
- Adlar ve adli tıp dosya numaraları ilk adımda silindi; hiçbir çıktıda yer almaz.

## 6. Sonuç ve öneriler

Geçiş azaldığında ölüm de azalıyor, ama yaklaşık yarı hızla. Bu sonuca ulaşmanın koşulu, verinin neyi ölçtüğünü sorgulamak oldu; tarih sorunu fark edilmeseydi “ilişki yok” sonucuna varılacaktı. Üç öneri sunuyoruz:

1.  Su, kurtarma işareti ve arama çalışmaları önce San Miguel, Nogales ve Sasabe’ye, haziran–ağustos aylarına yönelsin.
2.  Geçiş azaldı diye kaynaklar aynı hızla kesilmesin: geçiş yarıya inse taze ölüm %23 ile %36 arasında azalır.
3.  Ölüm istatistiklerinde yeni ölümler ile eski kalıntılar ayrı raporlansın.

**Kod ve veri erişimi.** Kod, toplu sonuç tabloları ve grafikler proje deposundadır. Kişi düzeyindeki ölüm verisi ad içerdiği için paylaşılmaz; kaynağından indirildiğinde bütün sonuçlar `python run_all.py` komutuyla yeniden üretilir.

# KISIM II – Teknik dokümantasyon

## 1. Sistemin yapısı

Proje, ham veriden sunuma kadar tek yönlü ilerleyen bir işlem hattıdır. Her program kendinden öncekinin yazdığı tabloyu okur, kendi sonucunu yeni bir dosyaya yazar. Hiçbir program ham dosyayı değiştirmez.

![Şekil 6. İşlem hattı: 22 program altı grupta çalışır.](img/akis.png)

**Şekil 6.** *İşlem hattı: 22 program altı grupta çalışır.*

### 1.1 Tasarım ilkeleri

- **Ham veri salt okunurdur.** Her dönüşüm kodda durur; elle düzeltme yapılmadı.
- **Önce ölçüt, sonra sonuç.** Önemli seçimlerde kural, sonuçlara bakılmadan önce programın başına yazıldı (03, 06, 07, 09, 10 ve 14 numaralı programlar).
- **Hata varsa dur.** Kritik varsayımlar `assert` ile denetlenir; tutmazsa program durur.
- **Aynı girdi, aynı çıktı.** Rastgelelik içeren her adımda sabit başlangıç değeri (seed) kullanılır.
- **Ad taşınmaz.** Kişi adları ve dosya numaraları, ilk temizlik adımında bellekten de çıkarılır.

### 1.2 Klasör yapısı

| Klasör ya da dosya         | İçerik                                                                                          |
|:---------------------------|:------------------------------------------------------------------------------------------------|
| `data/raw/`                | Ham veri. Ölüm dosyası depoda yoktur; nasıl indirileceği klasördeki README dosyasında yazılıdır |
| `data/processed/`          | Programların ürettiği toplu sonuç tabloları (CSV)                                               |
| `src/`                     | 01–22 numaralı programlar ve ortak çizim ayarları (`_plot_style.py`)                            |
| `figures/`                 | F1–F23 analiz şekilleri; `slides/` içinde büyük yazılı G01–G23                                  |
| `docs/`                    | Bu belge, rapor, program açıklamaları, karar günlüğü ve kaynakça                                |
| `sunum/`                   | Sunum dosyası                                                                                   |
| `01_`, `02_`, `03_*.ipynb` | Adım adım açıklamalı öğrenme defterleri                                                         |
| `run_all.py`               | Bütün programları sırayla çalıştıran dosya                                                      |

**Tablo 4.** Depodaki klasörler

## 2. Kurulum ve yeniden üretim

Python 3.10 ya da üstü gerekir. Bütün hat yaklaşık 1–2 dakikada tamamlanır.

1.  Depoyu indirin ve klasörü açın.
2.  Kütüphaneleri kurun: `pip install -r requirements.txt`
3.  Ölüm verisini Humane Borders’ın haritasından CSV olarak indirin ve `data/raw/ogis_migrant_deaths.csv` adıyla kaydedin.
4.  Çalıştırın: `python run_all.py`
5.  Tablolar `data/processed/`, şekiller `figures/` klasöründe oluşur. Her programın ekran çıktısı `run_log.txt` dosyasındadır.

| Yazılım                                | Sürüm | Kullanıldığı iş                      |
|:---------------------------------------|:------|:-------------------------------------|
| Python                                 | 3.13  | Çalışma ortamı                       |
| pandas [\[15\]](#ref-pandas)           | 3.0   | Tablo işlemleri                      |
| NumPy [\[24\]](#ref-numpy)             | 2.5   | Sayısal hesap                        |
| SciPy [\[16\]](#ref-scipy)             | 1.18  | Testler, yoğunluk kestirimi          |
| statsmodels [\[17\]](#ref-statsmodels) | 0.15  | Regresyon, HAC, rastgelelik testleri |
| scikit-learn [\[18\]](#ref-sklearn)    | 1.9   | PCA, sınıflandırma, kümeleme         |
| Matplotlib [\[25\]](#ref-matplotlib)   | 3.11  | Şekiller                             |
| pdfplumber [\[26\]](#ref-pdfplumber)   | 0.11  | PDF’ten tablo okuma                  |

**Tablo 5.** Sonuçların üretildiği yazılım sürümleri

**Sabit başlangıç değerleri.** Merkezi limit gösterimi, sınıflandırma ve kümelemede 42; eksik değer ve yapay veri deneyinde 22 kullanıldı. Ölüm verisi her ay güncellendiği için bugün indirilen dosya 4.527’den fazla kayıt içerebilir ve sayılar biraz değişebilir.

| Belirti                                      | Neden                                    | Çözüm                                           |
|:---------------------------------------------|:-----------------------------------------|:------------------------------------------------|
| “Eksik kütüphane var”                        | Kurulum yapılmamış                       | Ekranda yazan `pip install` komutunu çalıştırın |
| `FileNotFoundError: ogis_migrant_deaths.csv` | Ölüm dosyası eklenmemiş                  | Dosyayı `data/raw/` içine doğru adla koyun      |
| `AssertionError: FY2020 kaynaklar uyuşmuyor` | Yakalama dosyalarından biri farklı sürüm | Depodaki iki CBP dosyasını kullanın             |
| `eşlenmeyen arazi türü var`                  | Yeni veride yeni bir arazi adı var       | 07 numaralı programdaki sözlüğe adı ekleyin     |

**Tablo 6.** Sık karşılaşılan sorunlar

## 3. Veri

### 3.1 Kaynakların rolü

| Veri seti                                                                            | Kullanım                | Gerekçe                                       |
|:-------------------------------------------------------------------------------------|:------------------------|:----------------------------------------------|
| Humane Borders / Pima County [\[5\]](#ref-ogis)                                      | **Ana veri** (ölüm)     | Kişi düzeyinde, konumlu, 1981’den bugüne      |
| CBP aylık PDF, 2000–2020 [\[7\]](#ref-cbppdf)                                        | **Ana veri** (yakalama) | Sektör düzeyinde aylık sayı                   |
| TidyTuesday CBP kopyası, 2020–2024 [\[8\]](#ref-tidytuesday)                         | **Ana veri** (yakalama) | Sektör sütunu var; 2020 PDF ile birebir aynı  |
| CBP Southwest Land Border Encounters [\[27\]](#ref-cbpsbo)                           | Kullanılmadı            | Sektör sütunu yok; Tucson ayrılamıyor (K-002) |
| IOM Missing Migrants Project [\[28\]](#ref-iom)                                      | Yalnızca bağlam         | 2014’te başlıyor; geçiş sayısı yok (K-001)    |
| U.S. Census Bureau, Natural Earth [\[29\]](#ref-census), [\[30\]](#ref-naturalearth) | Sunum haritaları        | Eyalet, ilçe ve ülke sınırları                |

**Tablo 7.** İncelenen bütün veri setleri

### 3.2 Ham ölüm dosyasından kullanılan sütunlar

| Sütun                                  | Anlamı                         | Yapılan işlem                                                           |
|:---------------------------------------|:-------------------------------|:------------------------------------------------------------------------|
| `Name`, `ML Number`                    | Ad ve adli tıp dosya numarası  | **Silindi**; yalnızca “kimliği belirlendi mi?” bilgisi tutuldu          |
| `Reporting Date`                       | Bulunma tarihi                 | Mali yıla ve aya çevrildi                                               |
| `Post Mortem Interval`                 | Ölümle bulunma arasındaki süre | 0–6 arası sıralı değer; ilk ikisi “taze ölüm”                           |
| `Cause of Death`, `OME Determined COD` | Ölüm nedeni                    | 19 seviye 7 gruba indirildi (K-017)                                     |
| `Age`, `Sex`                           | Yaş ve cinsiyet                | 99 yaş boş değer yapıldı; yaş 4 gruba bölündü                           |
| `Corridor`                             | Geçiş bölgesi                  | 30’dan az kaydı olanlar “Diğer”                                         |
| `Surface Management`                   | Arazi yönetimi                 | 23 seviye 7 türe indirildi (K-018)                                      |
| `Location Precision`                   | Konumun kesinliği              | 1–4 arası sıralı; taşınmış ya da tarifsiz kayıtlar mekânsal analiz dışı |
| `Latitude`, `Longitude`                | Koordinat                      | Uzaklık, harita ve kümelemede kullanıldı                                |

**Tablo 8.** Ham sütunlar ve yapılan işlem

### 3.3 Aylık tablo: monthly_features.csv

Regresyonun ve aylık analizlerin dayandığı tablodur; 300 satırı vardır, her satır bir aydır.

| Sütun                                                                 | Tür                 | Açıklama                                                          |
|:----------------------------------------------------------------------|:--------------------|:------------------------------------------------------------------|
| `date`                                                                | tarih               | Ayın ilk günü (takvim)                                            |
| `fiscal_year`                                                         | tam sayı            | Mali yıl, 2000–2024                                               |
| `tucson_encounters`                                                   | tam sayı            | O ay Tucson Sektörü’nde yakalanan kişi                            |
| `title42_period`                                                      | evet/hayır          | Mart 2020 – Mayıs 2023                                            |
| `deaths`                                                              | tam sayı            | O ay bulunan bütün ölümler; ölüm olmayan ay 0’dır, eksik değildir |
| `deaths_recent`                                                       | tam sayı            | O ay bulunan taze ölümler                                         |
| `deaths_per_10k`                                                      | ondalık             | 10.000 yakalama başına ölüm                                       |
| `*_IQR`, `*_Z`, `*_RobustZ`                                           | evet/hayır          | Üç yönteme göre uç değer bayrağı                                  |
| `*_seasonal_rz`, `*_contextual`                                       | ondalık, evet/hayır | Aynı takvim ayına göre Robust Z ve bayrağı                        |
| `share_skeletal`, `share_federal`, `share_undetermined`, `share_heat` | 0–1                 | O ayki iskelet, koruma alanı, nedeni belirsiz ve sıcak payları    |
| `med_dist`, `med_town`                                                | km                  | Sınıra ve en yakın yerleşime medyan uzaklık                       |
| `season_sin`, `season_cos`                                            | −1…1                | Ayın döngüsel kodu; aralık ile ocak komşu kalır                   |
| `period`                                                              | kategori            | 2000–10, 2011–20, 2021–24                                         |
| `t`                                                                   | ondalık             | Başlangıçtan bu yana geçen yıl                                    |

**Tablo 9.** Aylık tablonun sütunları

### 3.4 Sonuç tabloları

| Dosya                                                                                                | Üreten | İçerik                                         |
|:-----------------------------------------------------------------------------------------------------|:-------|:-----------------------------------------------|
| `tucson_monthly_fy2000_fy2020`                                                                       | 01     | PDF’ten okunan 252 aylık yakalama              |
| `monthly_panel`                                                                                      | 02     | Ay düzeyinde birleşik tablo                    |
| `annual_sensitivity`                                                                                 | 03     | Yıllık toplamlar ve oranlar                    |
| `principal_moments`                                                                                  | 04     | Dağılım özeti ve normallik testleri            |
| `normalization_experiment`                                                                           | 06     | Altı ölçekleme yönteminin karşılaştırması      |
| `categorical_summary`, `regression_dummy_columns`                                                    | 07     | Kategori özeti ve 0/1 sütunları                |
| `outlier_method_comparison`, `monthly_panel_outliers`                                                | 09     | Uç değer sayıları ve bayrakları                |
| `outlier_impact`, `outlier_classification`                                                           | 10     | Uç değerlerin etkisi ve sınıfları              |
| `monthly_features`                                                                                   | 11     | Aylık özellik tablosu                          |
| `vif`, `pca_explained_variance`, `pca_loadings`, `pca_scores`                                        | 12     | Çoklu bağlantı ve PCA                          |
| `hypothesis_tests`, `nb_regression_*`, `proportional_counterfactual`                                 | 14     | Testler, regresyon, orantılı azalma hesabı     |
| `hotspots_*`, `corridor_month`, `hotspot_check`, `forecast_mae`                                      | 15     | Bölge payları, takvim, sınama ve tahmin hatası |
| `clt`, `randomness_tests`, `nb_hac_check`, `linear_vs_nb`, `ols_diagnostics`, `robustness_scenarios` | 17     | Teorem gösterimi ve sağlamlık                  |
| `classification_results`, `classification_vs_rule`, `logistic_coefficients`                          | 18     | Sınıflandırma                                  |
| `kmeans_*`, `dbscan_grid`, `corridor_similarity`                                                     | 19     | Kümeleme ve benzerlik                          |
| `undetermined_by_pmi`                                                                                | 21     | Bulunma süresine göre nedeni belirsiz payı     |
| `missing_value_experiment`, `scaling_experiment_8`, `synthetic_experiment`, `logic_rules`            | 22     | Karar deneyleri                                |

**Tablo 10.** data/processed klasöründeki sonuç dosyaları

## 4. Yöntemler: nedir, neden kullandık?

Her yöntem aynı sırayla açıklanır: tanım, seçilme nedeni, seçilmeyen seçenek ve projedeki sonuç. Yöntem seçiminde ders anlatımları [\[31\]](#ref-ders) ile iki temel kitaptan [\[32\]](#ref-packt2017), [\[33\]](#ref-dummies2024) yararlanıldı.

### 4.1 Eksik değer

**Nedir?** Bir bilginin kayıtta bulunmamasıdır. Kaydı silmek ya da boşluğu tahminle doldurmak en bilinen iki yoldur. Doğru seçim, eksikliğin rastgele olup olmadığına bağlıdır [\[9\]](#ref-little2019).

**Neden böyle karar verdik?** Yaş, kimliği belirlenemeyenlerin %98,6’sında eksik; yani boşluk rastgele değil. İki yolu da denedik. Bilinen yaşların %36’sı 30 kez gizlenip dört yöntemle dolduruldu (Tablo 11). Hata her yöntemde 8 yılın üstünde, yaşların yayılımı da %18–20 daraldı. Silmek ise 1.504 kaydı götürüyor ve bunların %94’ü eski kalıntı.

| Yöntem                  | Ortalama hata (yıl) | Yayılım kaybı |
|:------------------------|:--------------------|:--------------|
| Sil (yalnız bilinenler) | –                   | %0,4          |
| Ortalama                | 8,31                | %20,3         |
| Medyan                  | 8,27                | %20,1         |
| Koridor medyanı         | 8,28                | %19,6         |
| KNN (15 komşu)          | 8,48                | %18,5         |

**Tablo 11.** Yaş doldurma deneyi (30 tekrarın ortalaması)

**Karar.** Kayıt tutuldu, yaş “bilinmiyor” olarak ayrı bir grup yapıldı. Yaşla ilgili sonuçlar yalnızca bilinen 2.663 kişi için geçerlidir.

### 4.2 Merkez ve yayılım: ortalama, medyan, çarpıklık, basıklık

**Nedir?** Ortalama bütün değerlerin toplamının sayıya bölümüdür; medyan, sıralandığında ortada kalan değerdir. Çarpıklık dağılımın hangi yana uzadığını, basıklık uçların ne kadar ağır olduğunu ölçer:

$$g_1=\frac{\frac1n\sum (x_i-\bar x)^3}{s^3},\qquad g_2=\frac{\frac1n\sum (x_i-\bar x)^4}{s^4}-3$$

| Değişken                    | n     | Ortalama | Medyan   | Std. sapma | Çarpıklık | Basıklık |
|:----------------------------|:------|:---------|:---------|:-----------|:----------|:---------|
| Aylık yakalama              | 300   | 21.003,0 | 17.490,0 | 16.731,6   | 1,14      | 0,89     |
| Aylık ölüm (tümü)           | 300   | 13,9     | 12,0     | 9,3        | 1,80      | 5,62     |
| Aylık taze ölüm             | 300   | 5,5      | 3,5      | 6,2        | 2,04      | 5,46     |
| 10.000 yakalamada ölüm      | 300   | 13,2     | 8,7      | 13,8       | 1,76      | 3,05     |
| Yaş                         | 2.663 | 31,5     | 30,0     | 10,2       | 0,51      | 0,03     |
| Bulunma süresi sırası (0–6) | 3.954 | 2,8      | 3,0      | 2,4        | 0,13      | −1,60    |

**Tablo 12.** Değişkenlerin dağılım özeti

**Sonuç.** Aylık yakalama ortalaması 21.003’tür, ama 300 ayın yalnızca 27’si bu değere ±%10 yakınlıktadır. Ortalama tipik ayı anlatmıyor; bu yüzden medyan kullanıldı.

### 4.3 Normallik testleri

**Nedir?** Verinin çan eğrisine uyup uymadığını sınar. Shapiro–Wilk sıralı değerlerin normal dağılımdaki beklenen konumlarıyla uyumuna [\[34\]](#ref-shapiro1965), D’Agostino–Pearson çarpıklık ve basıklığa bakar [\[35\]](#ref-dagostino1973). **Sonuç:** altı değişkenin hiçbiri normal değil (p \< 0,001). Büyük örneklemlerde küçük sapmalar da anlamlı çıktığı için karar Q–Q grafiğiyle birlikte verildi. Bu sonuç, sonraki bütün seçimleri belirledi: Z-score, Pearson ve t-testi ana hesapta kullanılmadı.

### 4.4 Ölçekleme

**Nedir?** Farklı büyüklükteki değişkenleri ortak bir ölçeğe getirir. Üç temel yöntem:

$$x'_{\text{minmax}}=\frac{x-\min}{\max-\min},\qquad x'_{z}=\frac{x-\bar x}{s},\qquad x'_{\text{robust}}=\frac{x-\text{medyan}}{Q_3-Q_1}$$

**Nasıl seçtik?** En uç ay çıkarıldığında diğer ayların ölçeklenmiş değerinin ne kadar oynadığına bakıldı. Kayma ne kadar küçükse yöntem o kadar dayanıklıdır.

| Yöntem            | Kayma | Yeni çarpıklık | Değerlendirme                   |
|:------------------|:------|:---------------|:--------------------------------|
| Min-Max           | 0,311 | 1,80           | Uç aya çok duyarlı              |
| Z-score           | 0,044 | 1,80           | Normallik ister                 |
| MaxAbs            | 0,311 | 1,80           | Uç aya çok duyarlı              |
| Ondalık (10^k)    | 0,000 | 1,80           | Dayanıklı, ama ortak merkez yok |
| Vektör normu (L2) | 0,044 | 1,80           | Ortak merkez yok                |
| Robust            | 0,000 | 1,80           | **Seçildi**                     |
| Log(1+x)          | 0,000 | −0,64          | Dağılımın şeklini değiştiriyor  |

**Tablo 13.** Ölçekleme yöntemleri, aylık ölüm verisi (ham çarpıklık 1,80)

| Veri                 | Min-Max | Z-score | Robust |
|:---------------------|:--------|:--------|:-------|
| Normal (onlar)       | 7,33    | 0,13    | 0,00   |
| Düzgün (onlar)       | 3,39    | 0,03    | 0,00   |
| Sağa çarpık (binler) | 1,58    | 0,15    | 0,00   |
| Çift tepeli (binler) | 3,17    | 0,04    | 0,42   |

**Tablo 14.** Yapay veriyle sınama: aşırı bir değer eklenince kayma

**Sınırı.** Robust dört yapay verinin üçünde en dayanıklı yöntemdir. Çift tepeli veride Z-score daha iyidir, çünkü medyan iki tepenin arasındaki boşluğa düşer. Bizim aylık sayılarımız sağa çarpık olduğundan Robust uygundur.

### 4.5 Uç değer

**Nedir?** Diğerlerinden belirgin biçimde ayrılan değerdir. Üç küresel kural karşılaştırıldı: Tukey’in IQR kuralı [\[36\]](#ref-tukey1977), Z-score ve medyana dayalı Robust Z [\[37\]](#ref-iglewicz1993):

$$x<Q_1-1{,}5\,IQR \ \text{ya da}\ x>Q_3+1{,}5\,IQR,\qquad |z|>3,\qquad \left|\frac{0{,}6745\,(x-\text{medyan})}{MAD}\right|>3{,}5$$

| Değişken               | IQR | Z-score | Robust Z | Z-score’un kaçırdığı |
|:-----------------------|:----|:--------|:---------|:---------------------|
| Aylık yakalama         | 6   | 4       | 2        | 2                    |
| Aylık ölüm (tümü)      | 16  | 5       | 6        | 11                   |
| Aylık taze ölüm        | 15  | 7       | 18       | 11                   |
| 10.000 yakalamada ölüm | 26  | 7       | 21       | 19                   |
| Yaş                    | 27  | 16      | 2        | 11                   |

**Tablo 15.** Yöntemlerin işaretlediği değer sayısı

**Bağlam.** 8 ölüm temmuzda olağan, ocakta değildir. Bu yüzden her ay kendi takvim ayının diğer yıllarıyla da karşılaştırıldı. Ocak 2010’daki 8 taze ölüm (altısı soğuktan) böyle bulundu; küresel yöntemler onu görmedi.

![Şekil 7. Takvim aylarına göre aylık taze ölüm. Kırmızı noktalar kendi ayı içinde uç değerdir.](../figures/slides/G07_outlier_baglam.png)

**Şekil 7.** *Takvim aylarına göre aylık taze ölüm. Kırmızı noktalar kendi ayı içinde uç değerdir.*

**Karar.** Hatalı tek değer (99 yaş) boş yapıldı. Gerçek olaylar silinmedi; analiz onlarsız tekrarlandı. Yakalama–taze ölüm ilişkisi 0,68–0,72 arasında kaldı. Bütün ölümlerdeki zayıf ilişki ise işaret değiştirecek kadar kararsız çıktığı için bulgu sayılmadı.

### 4.6 Kategorik veriyi sayıya çevirme

**Nedir?** Modeller metin okuyamaz. **One-hot** kodlama, sırası olmayan her kategori için ayrı bir 0/1 sütunu açar. Sırası olan bilgilerde sıra numarası kullanılır. **Neden?** Bölgelere 1, 2, 3 demek, Sasabe’yi San Miguel’in üç katı yapardı; oysa aralarında sıra yok. **Sonuç:** 30 adet 0/1 sütunu. Regresyonda her gruptan en sık görülen seviye başvuru olarak dışarıda bırakıldı, 26 sütun kaldı. Yaş dört gruba bölündü: 0–17, 18–29, 30–44, 45 ve üstü.

### 4.7 Yeni değişken üretme

Sınıra uzaklık, noktanın dört köşeli sınır hattına en kısa mesafesidir. Koordinatlar önce kilometreye çevrildi ($k_x=111{,}32\cos 32^\circ$, $k_y=110{,}57$), sonra düzlemde Öklid uzaklığı alındı; bu ölçekte hata %1’in altındadır. En yakın yerleşime uzaklık, 20 yerleşimin yaklaşık merkezlerine göre hesaplandı ve ıssızlığın vekili olarak kullanıldı. Ay, döngüsel kodlandı: $\sin(2\pi a/12)$ ve $\cos(2\pi a/12)$. Böylece aralık ile ocak birbirine komşu kalır.

### 4.8 Çoklu bağlantı (VIF) ve temel bileşenler (PCA)

**VIF** bir değişkenin diğerleriyle ne kadar açıklanabildiğini ölçer: $VIF_j = 1/(1-R_j^2)$. Eşik değerler kesin kural değildir [\[38\]](#ref-obrien2007); biz 5’in üstünü uyarı saydık. “Nedeni belirsiz payı” 5,62 çıktı ve iskelet payını tekrarladığı için regresyona alınmadı. **PCA** değişkenleri, bilgiyi en çok taşıyan eksenlerde özetler [\[39\]](#ref-jolliffe2002). Sekiz aylık ölçünün bilgisinin %35,8’i birinci, %26,3’ü ikinci eksendedir; ikisi birlikte %62. Birinci eksen ölümün tazeliğini, ikincisi uzaklığı anlatır. PCA veriyi tanımak için kullanıldı; ana hesapta özgün değişkenler kaldı, çünkü bileşenlerin yorumu daha zordur.

| Değişken                  | VIF  | 1\. eksen | 2\. eksen |
|:--------------------------|:-----|:----------|:----------|
| Yakalama                  | 1,52 | 0,28      | 0,10      |
| Taze ölüm                 | 2,42 | 0,55      | 0,05      |
| İskelet payı              | 3,37 | −0,38     | 0,01      |
| Nedeni belirsiz payı      | 5,62 | −0,41     | −0,05     |
| Federal alan payı         | 1,30 | −0,30     | −0,15     |
| Sıcak maruziyeti payı     | 3,37 | 0,39      | −0,04     |
| Sınıra mesafe (medyan)    | 1,38 | 0,01      | 0,88      |
| Yerleşime mesafe (medyan) | 1,36 | −0,26     | 0,43      |

**Tablo 16.** VIF değerleri ve ilk iki eksendeki ağırlıklar

### 4.9 Spearman korelasyonu

**Nedir?** İki değişkenin sıralamalarının uyumudur; −1 ile +1 arasındadır [\[10\]](#ref-spearman1904). Eşit değer yoksa

$$\rho = 1-\frac{6\sum d_i^2}{n(n^2-1)}$$

yazılır; $d_i$ iki sıralama arasındaki farktır. **Neden Pearson değil?** Pearson doğrusal ilişki arar ve uç yıllardan kolay etkilenir. **Sonuç:** taze ölümde ρ = 0,71, bütün ölümlerde 0,14.

### 4.10 Hipotez testi ve p değeri

**Nedir?** Önce “etki yok” diyen H0 kurulur. p değeri, H0 doğru olsaydı eldeki kadar ya da daha uç bir sonucun görülme olasılığıdır. 0,05’in altındaysa H0 reddedilir. Reddedilememesi H0’ın doğru olduğunu göstermez. Büyük örneklemde küçük farklar da anlamlı çıkabildiği için etki büyüklüğü birlikte verildi. Kullanılan testler: iki grubu karşılaştıran Mann–Whitney [\[40\]](#ref-mann1947), üç dönem için Kruskal–Wallis [\[11\]](#ref-kruskal1952), oranlar için ki-kare ve Cramér V [\[12\]](#ref-cramer1946). Hepsi normallik istemez.

|     | Test                                                 | İstatistik                    | p        | Karar            |
|:----|:-----------------------------------------------------|:------------------------------|:---------|:-----------------|
| H1  | Spearman yıllık: yakalama ~ taze ölüm                | ρ=0,71                        | \< 0,001 | H0 reddedildi    |
| H1  | Spearman yıllık: yakalama ~ tüm ölüm                 | ρ=0,14                        | 0,491    | H0 reddedilemedi |
| H1  | Spearman aylık: yakalama ~ taze ölüm                 | ρ=0,37                        | \< 0,001 | H0 reddedildi    |
| H1  | Spearman aylık: yakalama ~ tüm ölüm                  | ρ=−0,03                       | 0,590    | H0 reddedilemedi |
| H2  | Kruskal-Wallis: yerleşime uzaklık × 3 dönem          | H=76,2                        | \< 0,001 | H0 reddedildi    |
| H2  | Mann-Whitney: yerleşime uzaklık 2000–10 / 2011–20    | medyan 19,3 → 24,8 km         | \< 0,001 | H0 reddedildi    |
| H2  | Kruskal-Wallis: sınıra uzaklık × 3 dönem             | H=153,1                       | \< 0,001 | H0 reddedildi    |
| H2  | Mann-Whitney: sınıra uzaklık 2000–10 / 2011–20       | medyan 41,8 → 34,2 km         | \< 0,001 | H0 reddedildi    |
| H2  | Mann-Whitney: yerleşime uzaklık, iskelet / taze/yeni | medyan 24,2 / 20,4 km         | \< 0,001 | H0 reddedildi    |
| H3  | Ki-kare: iskelet kalıntısı × dönem                   | χ²=178,8, sd=2, Cramér V=0,21 | \< 0,001 | H0 reddedildi    |
| H3  | Ki-kare: federal koruma alanı × dönem                | χ²=173,7, sd=2, Cramér V=0,20 | \< 0,001 | H0 reddedildi    |

**Tablo 17.** Bütün hipotez testleri

### 4.11 Regresyon ve esneklik

**Nedir?** Bir sonucu birden çok etkenle açıklar ve her etkenin payını, diğerleri sabitken ayırır. Yazın hem geçiş hem sıcaklık değiştiği için bu ayrım gereklidir. Üç tür denendi.

| Tür                         | Bizde çıkan sorun                                                                                  | Karar       |
|:----------------------------|:---------------------------------------------------------------------------------------------------|:------------|
| Doğrusal (en küçük kareler) | 40 ayda eksi ölüm tahmini (en düşük −3,2); kalıntılar değişen varyanslı [\[41\]](#ref-breusch1979) | Elendi      |
| Poisson                     | Varyansın ortalamaya eşit olmasını ister; bizde 2,66 kat. AIC 1.633 [\[42\]](#ref-akaike1974)      | Elendi      |
| Negatif binom               | Aşırı yayılımı modeller. AIC 1.450                                                              | **Seçildi** |

**Tablo 18.** Regresyon türlerinin karşılaştırması

Negatif binomda varyans, ortalamadan ek bir terimle ayrılır [\[13\]](#ref-cameron2013):

$$\mathrm{Var}(y)=\mu+\alpha\mu^2,\qquad \ln\mu=\beta_0+\beta_1\ln x+\dots\ \Rightarrow\ \beta_1=\frac{\partial\ln\mu}{\partial\ln x}$$

**Esneklik nasıl okunur?** Yakalama ve ölüm logaritmik ölçekte bağlandığı için $\beta_1$ yüzde değişimlerin oranıdır. Geçiş %10 azalırsa ölüm $0{,}9^{0{,}51}\approx 0{,}95$ katına iner, yani yaklaşık %5 azalır. Geçiş yarıya inerse $0{,}5^{0{,}51}\approx 0{,}70$: yaklaşık %30 azalma (güven aralığıyla %23–%36). **0,51 bir hedef değil, veriden çıkan tahmindir.**

| Bağımlı değişken | Etken               | Katsayı | %95 güven aralığı | p        |
|:-----------------|:--------------------|:--------|:------------------|:---------|
| Taze ölüm        | Yakalama (esneklik) | 0,51    | 0,37 – 0,64       | \< 0,001 |
| Taze ölüm        | Yıl                 | 0,00    | −0,02 – 0,02      | 0,972    |
| Taze ölüm        | Title 42            | 0,13    | −0,19 – 0,46      | 0,422    |
| Bütün ölümler    | Yakalama (esneklik) | 0,08    | −0,01 – 0,17      | 0,078    |
| Bütün ölümler    | Yıl                 | 0,02    | 0,00 – 0,04       | 0,055    |
| Bütün ölümler    | Title 42            | −0,01   | −0,29 – 0,26      | 0,936    |

**Tablo 19.** Negatif binom modeli, 300 ay, Newey–West güven aralığı

### 4.12 Merkezi limit teoremi ve güven aralığı

**Nedir?** Tek tek değerler nasıl dağılırsa dağılsın, yeterince büyük örneklemlerin ortalamaları çan eğrisine yaklaşır. Güven aralığı, tahminin yanılma payını bu yaklaşıma dayanarak verir. **Bizde.** 300 aydan yinelemeli olarak 10.000’er örneklem çekildi: tek ayların çarpıklığı 2,01 iken 30 ayın ortalamasında 0,34’e indi. **Dikkat:** teorem ham veriyi normal yapmaz ve bağımsız gözlem ister; aylar bağımsız olmadığı için bir sonraki düzeltme gereklidir.

| Ay sayısı | Standart hata | Kuramsal değer | Çarpıklık |
|:----------|:--------------|:---------------|:----------|
| 1         | 6,15          | 6,20           | 2,01      |
| 5         | 2,78          | 2,77           | 0,87      |
| 30        | 1,14          | 1,13           | 0,34      |
| 100       | 0,61          | 0,62           | 0,13      |

**Tablo 20.** Örneklem büyüklüğüne göre ortalamaların dağılımı

### 4.13 Rastgelelik ve Newey–West düzeltmesi

**Nedir?** Ardışık aylar birbirine bağlıysa klasik standart hatalar iyimser olur. Runs testi [\[43\]](#ref-wald1940) ve Ljung–Box testi [\[44\]](#ref-ljung1978) bu bağı arar. **Sonuç:** ham seride bağ güçlü; model kalıntısında Runs testi temiz (p = 0,42), Ljung–Box ise küçük bir gecikmeli ilişki buluyor. Bu yüzden 12 aylık Newey–West standart hataları kullanıldı [\[14\]](#ref-newey1987). 0,51 sonucu sağlam kaldı. Bütün ölümlerdeki “yılda %2 artış” bulgusu ise p = 0,001’den 0,055’e çıktı ve sonuç listesinden çıkarıldı (K-038).

### 4.14 Eğitim–test ayrımı ve tahmin hatası

**Nedir?** Model, kurulurken görmediği veride sınanır; aksi hâlde ezber ölçülür. Zaman verisinde bölme rastgele değil, tarihe göre yapılır: eğitim 2000–2019, test 2020–2024. Hata ölçüsü ortalama mutlak hatadır: $MAE=\frac1n\sum|y_i-\hat y_i|$. **Sonuç:** model 2,98; bütün eğitim yıllarının mevsim ortalaması 3,10; son beş yılın mevsim ortalaması 3,72. Üstünlük küçüktür ve ani sıçramalar yakalanamaz.

![Şekil 8. Gerçekleşen ve tahmin edilen aylık taze ölüm.](../figures/slides/G08_tahmin.png)

**Şekil 8.** *Gerçekleşen ve tahmin edilen aylık taze ölüm.*

### 4.15 Yoğunluk ve bölge analizi

Çekirdek yoğunluk kestirimi, noktalardan pürüzsüz bir yoğunluk yüzeyi çıkarır [\[45\]](#ref-silverman1986). En yoğun beş hücre (yaklaşık 10 km) taze ölümlerin yalnızca %9’unu içeriyor; ölümler dağınık. Bölge düzeyinde ise üç bölge %63’e ulaşıyor. Bu yüzden öneri nokta değil, bölge ve mevsim ölçeğinde verildi. Bölgeler sonuca bakılarak seçildiği için aynı desen, seçimde kullanılmayan 2000–14 yıllarında sınandı: %37’ye karşı %38.

### 4.16 Sınıflandırma

**Nedir?** Bir kaydın hangi gruba ait olduğunu tahmin eder. Soru: “Bu taze ölüm sıcaktan mı?” Lojistik regresyon bir olasılık hesaplar; Naive Bayes özellikleri bağımsız sayarak olasılıkları çarpar; KNN en benzer eski kayıtların çoğunluğuna uyar [\[46\]](#ref-cover1967); SVM iki grubu ayıran en geniş boşluğu arar [\[47\]](#ref-cortes1995). **Ölçü:** test kayıtlarının %77’si sıcaktan olduğu için düz doğruluk yanıltır; iki sınıfın başarısının ortalaması olan dengeli doğruluk kullanıldı [\[48\]](#ref-brodersen2010). **Önlem:** aynı toplu olayın kurbanları çapraz doğrulamada aynı parçada tutuldu; yoksa model cevabı komşu kayıttan öğrenirdi.

| Yöntem                   | Dengeli doğruluk | Kesinlik | Duyarlılık | F1   | AUC  |
|:-------------------------|:-----------------|:---------|:-----------|:-----|:-----|
| Çoğunluk sınıfı          | %50,0            | 0,77     | 1,00       | 0,87 | 0,50 |
| Basit kural: Mayıs–Eylül | %77,8            | 0,90     | 0,87       | 0,89 | 0,78 |
| Lojistik regresyon       | %72,6            | 0,89     | 0,80       | 0,84 | 0,85 |
| Naive Bayes              | %73,8            | 0,88     | 0,86       | 0,87 | 0,82 |
| KNN                      | %73,0            | 0,87     | 0,95       | 0,91 | 0,81 |
| SVM (RBF)                | %71,4            | 0,87     | 0,84       | 0,86 | 0,80 |

**Tablo 21.** Sınıflandırma sonuçları, test 2020–2024, n = 310

**Sonuç.** Basit kural dört algoritmanın da önünde. 2.000 yeniden örneklemeyle [\[49\]](#ref-efron1993) hesaplanan farklarda lojistik regresyon ve SVM kuralın anlamlı biçimde gerisinde; Naive Bayes ve KNN için fark kesin değil. Lojistik regresyonun AUC değeri daha yüksek olduğundan riski sıralamada yararlı olabilir.

### 4.17 Kümeleme

**Nedir?** Kayıtları önceden etiket vermeden gruplar. K-Means her noktayı en yakın merkeze bağlar ve merkezleri yeniden hesaplar [\[50\]](#ref-macqueen1967). DBSCAN yoğun bölgeleri bulur, seyrek noktaları gürültü sayar [\[51\]](#ref-ester1996). Küme sayısı silhouette [\[52\]](#ref-rousseeuw1987) ve Davies–Bouldin [\[53\]](#ref-davies1979) ölçüleriyle seçildi; kararlılık ve bölgelerle uyum düzeltilmiş Rand indeksiyle ölçüldü [\[54\]](#ref-hubert1985).

| k   | Silhouette | Davies–Bouldin | Kararlılık (ARI) | Rastgele noktalarda silhouette |
|:----|:-----------|:---------------|:-----------------|:-------------------------------|
| 2   | 0,428      | 0,863          | 0,96             | 0,468                          |
| 3   | 0,421      | 0,852          | 0,99             | 0,358                          |
| 4   | 0,450      | 0,769          | 0,99             | 0,361                          |
| 5   | 0,465      | 0,694          | 0,99             | 0,377                          |
| 6   | 0,448      | 0,741          | 0,93             | 0,396                          |
| 7   | 0,415      | 0,797          | 0,95             | 0,382                          |
| 8   | 0,409      | 0,827          | 0,91             | 0,370                          |

**Tablo 22.** K-Means için küme sayısı seçimi

**Sonuç.** İki ölçü de beş kümeyi seçiyor. Silhouette 0,465; aynı alandaki rastgele noktalarda 0,377. Yapı var, ama orta güçte. DBSCAN (5 km, 20 kayıt) noktaların %45’ini hiçbir kümeye koymadı; ölümler ayrık adalarda değil, geniş alanlardadır.

![Şekil 9. K-Means ile bulunan beş küme ve küme sayısına göre silhouette.](../figures/slides/G14_kumeleme.png)

**Şekil 9.** *K-Means ile bulunan beş küme ve küme sayısına göre silhouette.*

### 4.18 Kosinüs benzerliği

Bölgelerin 12 aylık ölüm profilleri $\cos\theta=\frac{a\cdot b}{\|a\|\|b\|}$ ile karşılaştırıldı. Öklid uzaklığı yerine kosinüs seçildi, çünkü bölgelerin büyüklüğü (601’e karşı 32 kayıt) sonucu belirlemesin istendi. En benzer çift San Miguel–Cowlick (0,97), en farklı çift Douglas–Cabeza Prieta (0,66).

## 5. Programlar

Projede 22 program ve bir ortak ayar dosyası vardır. Altı gruba ayrılırlar. Çalışma sırası numara sırasıdır.

| Grup                      | Programlar | Cevapladığı soru                         |
|:--------------------------|:-----------|:-----------------------------------------|
| Veriyi hazırlama          | 01–03      | Veri doğru mu, neyi ölçüyor?             |
| Veriyi tanıma             | 04–08, 22  | Dağılım nasıl, hangi yöntem uygun?       |
| Uç değer ve yeni değişken | 09–12      | Hangi ay olağan dışı, hangi bilgi eksik? |
| İlişki ve regresyon       | 13, 14, 17 | Geçiş ölümü ne kadar etkiliyor?          |
| Tahmin ve gruplama        | 15, 18, 19 | Nerede, ne zaman, ne kadar?              |
| Görselleştirme            | 16, 20, 21 | Sonuç nasıl anlatılır?                   |

**Tablo 23.** Program grupları

### 5.1 Veriyi hazırlama (01–03)

#### 01 – extract_cbp_pdf.py

**Amaç.** 2000–2020 yakalama sayıları yalnızca PDF olarak yayımlandı. Program tabloyu elle yazmanın getireceği hataları önler.

**Nasıl çalışır?** Her sayfa bir mali yıldır. Program sayfadan yılı okur, “Tucson” ile başlayan satırı bulur, 12 aylık değeri ve yıllık toplamı ayırır. Ekim, kasım ve aralık bir önceki takvim yılına yazılır.

- **Girdi:** `cbp_monthly_fy2000_fy2020.pdf`
- **Çıktı:** `tucson_monthly_fy2000_fy2020.csv` (252 satır)
- **Sonuç:** 21 yılın aylık sayıları kullanılabilir bir tabloya dönüştü.
- **Denetim:** Her yılda 12 ayın toplamı belgedeki toplamla karşılaştırılır; tutmazsa program durur (21/21).

#### 02 – clean_and_merge.py

**Amaç.** Ölümler kişi kişi, yakalamalar ay ay tutulur. Karşılaştırmak için aynı takvime gelmeleri gerekir.

**Nasıl çalışır?** Önce ad ve dosya numarası silinir. Yazım farkları giderilir, 99 yaş boş yapılır, tarih mali yıla çevrilir. Bulunma süresi sıralı değere dönüştürülür ve taze ölüm bayrağı eklenir. Kayıtlar aya göre sayılıp yakalamayla birleştirilir; ölüm olmayan ay 0 yazılır.

- **Girdi:** Ham ölüm dosyası, 01’in çıktısı, `cbp_resp_tidytuesday.csv`
- **Çıktı:** `monthly_panel.csv`; kişi düzeyindeki `deaths_clean.csv` paylaşılmaz
- **Sonuç:** 4.527 kayıttan 4.167’si 2000–2024 aralığında; 300 aylık tek tablo.
- **Denetim:** 2020’nin iki kaynakta ay ay aynı olması ve toplamların tutması denetlenir.

#### 03 – sensitivity_test.py

**Amaç.** Kayıttaki tarihin bulunma tarihi olması sonuçları bozuyor mu?

**Nasıl çalışır?** Dört ölçüt programın başında, sonuçlardan önce yazılıdır: oran artışı iki seride de en az 3 kat; seyir uyumu ρ ≥ 0,70; ham ilişkinin aynı yönde olması; yaz payının taze ölümlerde daha yüksek olması. Ölçütler sırayla sınanır.

- **Girdi:** `monthly_panel.csv`
- **Çıktı:** `annual_sensitivity.csv`
- **Sonuç:** İkinci ve dördüncü ölçüt karşılandı, birinci ve üçüncü karşılanmadı. Zaman analizi taze ölümlere geçirildi.
- **Denetim:** Eşikler sonuç görüldükten sonra değiştirilmedi.

### 5.2 Veriyi tanıma (04–08, 22)

#### 04 – principal_moments.py

**Amaç.** Hangi testin uygun olduğu dağılıma bağlıdır.

**Nasıl çalışır?** Altı değişken için ortalama, medyan, mod, varyans, çeyrekler, çarpıklık ve basıklık hesaplanır; iki normallik testi uygulanır. Kovaryans ve korelasyon matrisleri yazdırılır.

- **Girdi:** `monthly_panel.csv`, `deaths_clean.csv`
- **Çıktı:** `principal_moments.csv`
- **Sonuç:** Hiçbir değişken normal dağılmıyor.

#### 05 – distribution_plots.py

**Amaç.** Tek bir sayı iki tepeli bir dağılımı gizleyebilir.

**Nasıl çalışır?** Histogram, yoğunluk eğrisi, kutu grafiği ve Q–Q grafiği çizilir.

- **Girdi:** `monthly_panel.csv`, `deaths_clean.csv`
- **Çıktı:** F1–F4
- **Sonuç:** Bulunma süresi iki tepeli: insanlar ya hemen ya da aylar sonra bulunuyor.

#### 06 – normalization_experiment.py

**Amaç.** Yakalama on binlerle, ölüm onlarla ölçülüyor.

**Nasıl çalışır?** Altı yöntem üç ölçütle karşılaştırılır: dağılımın şeklini korumak, uç aya dayanıklılık, verinin orta bölümünü ezmemek. Seçim kuralı programın başında yazılıdır.

- **Girdi:** `monthly_panel.csv`
- **Çıktı:** `normalization_experiment.csv`, F5–F6
- **Sonuç:** Robust seçildi: ölümlerde kayma 0,000; Z-score’da 0,044; Min-Max’ta 0,311.

#### 07 – categorical_encoding.py

**Amaç.** Modeller “San Miguel” gibi metinleri okuyamaz.

**Nasıl çalışır?** Kategorilerin envanteri çıkarılır. Ölüm nedeni 7, arazi türü 7 gruba indirilir; 30’dan az kaydı olan bölgeler birleştirilir. Yaş gruplanır. Sırasız bilgiler one-hot, sıralı bilgiler sıra numarasıyla kodlanır.

- **Girdi:** `deaths_clean.csv`
- **Çıktı:** `categorical_summary.json`, `regression_dummy_columns.csv`
- **Sonuç:** 30 adet 0/1 sütunu. Yaş eksikliğinin rastgele olmadığı burada saptandı.
- **Denetim:** Eşleşmeyen arazi adı kalırsa program durur.

#### 08 – categorical_plots.py

**Amaç.** Nedeni belirsiz ölümler yıllar içinde artıyor mu?

**Nasıl çalışır?** Yıllara göre ölüm nedeni, koruma alanı ve iskelet kalıntısı payları çizilir.

- **Girdi:** `deaths_encoded.csv`
- **Çıktı:** F7–F8
- **Sonuç:** Nedeni belirsiz payı 2000–04’te %23, 2015–19’da %76. Koruma alanı ve iskelet payı birlikte artıyor (r = 0,65).

#### 22 – missing_scaling_experiments.py

**Amaç.** “Yaşı neden doldurmadınız, neden Robust?” sorularına sayıyla cevap verir.

**Nasıl çalışır?** Dört deney içerir: bilinen yaşların %36’sını gizleyip doldurmak (30 tekrar); sekiz ölçekleme seçeneği; dört yapay veri; altı mantık kuralı.

- **Girdi:** `deaths_features.csv`, `monthly_panel.csv`
- **Çıktı:** `missing_value_experiment.csv`, `scaling_experiment_8.csv`, `synthetic_experiment.csv`, `logic_rules.csv`, F22
- **Sonuç:** Doldurulan yaş yaklaşık 8 yıl şaşıyor. Robust dört yapay verinin üçünde en dayanıklı.
- **Denetim:** Mantık kuralları birbiriyle çelişen kayıtları arar.

### 5.3 Uç değer ve yeni değişken (09–12)

#### 09 – outlier_analysis.py

**Amaç.** Tek bir uç ay modeli bozabilir.

**Nasıl çalışır?** IQR, Z-score ve Robust Z aynı veriye uygulanır. Her ay kendi takvim ayıyla da karşılaştırılır. Aynı gün 10 km içinde en az üç ölüm varsa toplu olay sayılır; uzaklık küresel (Haversine) formülle bulunur. İmkânsız koordinat ve tarih aranır.

- **Girdi:** `monthly_panel.csv`, `deaths_encoded.csv`
- **Çıktı:** `outlier_method_comparison.csv`, `monthly_panel_outliers.csv`
- **Sonuç:** Aylık ölümde 16, 5 ve 6 ay işaretlendi. 54 kümede 218 ölüm var.
- **Denetim:** Arizona dışında koordinat ve aralık dışı tarih yok.

#### 10 – outlier_impact.py

**Amaç.** Gerçek ölümleri sessizce silmek yanlış olurdu.

**Nasıl çalışır?** Uç değerler sınıflandırılır: hatalı, gerçek ama mevsimsel, gerçek ve bağlamsal, tek olay, toplu bulunma. Ana sonuçlar bunlar çıkarılarak yeniden hesaplanır. Kural: yön aynı ve değişim %20’den azsa sonuç dayanıklıdır.

- **Girdi:** 09’un çıktıları
- **Çıktı:** `outlier_impact.csv`, `outlier_classification.csv`, F9
- **Sonuç:** Taze ölüm ilişkisi 0,68–0,72 arasında. 54 kümenin 28’i, eski kalıntıların aynı gün bulunması.

#### 11 – feature_engineering.py

**Amaç.** Ham veride “ne kadar ıssız?” sorusunun cevabı yok.

**Nasıl çalışır?** Sınıra ve 20 yerleşime uzaklık, mevsim, üç dönem ve iskelet bayrağı üretilir. Kişi kayıtları aya göre özetlenir; ay döngüsel kodlanır.

- **Girdi:** 09’un çıktıları
- **Çıktı:** `monthly_features.csv`
- **Sonuç:** Sınıra medyan uzaklık 42 → 34 → 28 km; yerleşime uzaklık 19 → 25 → 23 km.
- **Denetim:** Konumu güvenilmez kayıtlarda uzaklık hesaplanmaz.

#### 12 – pca_feature_selection.py

**Amaç.** Aynı bilgiyi iki kez vermek modeli kararsızlaştırır.

**Nasıl çalışır?** Sekiz aylık ölçü Robust ölçeklenir; VIF hesaplanır, PCA uygulanır. Payları hesaplanamayan dört ay dışarıda kalır (296 ay).

- **Girdi:** `monthly_features.csv`
- **Çıktı:** `vif.csv`, `pca_*.csv`, F10
- **Sonuç:** “Nedeni belirsiz payı” çıkarıldı (VIF 5,62). İlk iki eksen bilginin %62’si.

### 5.4 İlişki ve regresyon (13, 14, 17)

#### 13 – causal_eda_plots.py

**Amaç.** Test etmeden önce ilişkinin biçimini görmek gerekir.

**Nasıl çalışır?** Zaman çizelgesi, saçılım, harita ve dönemlere göre uzaklık grafikleri çizilir.

- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** F11–F14
- **Sonuç:** Taze ölüm geçişle birlikte azalıp artıyor; bütün ölümlerde bu görünmüyor.

#### 14 – hypothesis_tests_regression.py

**Amaç.** Projenin ana sorusunu yanıtlar.

**Nasıl çalışır?** Spearman, Kruskal–Wallis, Mann–Whitney ve ki-kare testleri uygulanır. Sonra Poisson ve negatif binom regresyon kurulur, aşırı yayılım ve AIC ile seçim yapılır. Son olarak orantılı azalma hesabıyla sağlama yapılır.

- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** `hypothesis_tests.csv`, `nb_regression_*.csv`, `proportional_counterfactual.csv`
- **Sonuç:** ρ = 0,71; **esneklik 0,51**. Orantılı olsaydı 48 beklenirdi, gerçekleşen 134.

#### 17 – linear_clt_randomness.py

**Amaç.** Kendi sonucumuzu çürütmeyi dener.

**Nasıl çalışır?** Dört bölümü vardır: merkezi limit teoremi gösterimi, rastgelelik testleri ve Newey–West düzeltmesi, doğrusal regresyonla karşılaştırma, 17 ek kurulum.

- **Girdi:** `monthly_features.csv`, `deaths_features.csv`, `deaths_clean.csv`
- **Çıktı:** `clt.csv`, `randomness_tests.csv`, `nb_hac_check.csv`, `linear_vs_nb.csv`, `robustness_scenarios.csv`, F17–F18, F23
- **Sonuç:** 0,51 sağlam. Doğrusal model 40 ayda eksi ölüm tahmin etti. “Yılda %2 artış” elendi.

### 5.5 Tahmin ve gruplama (15, 18, 19)

#### 15 – hotspot_forecast.py

**Amaç.** Analizin öneriye dönüşmesi için yer ve zaman gerekir.

**Nasıl çalışır?** Son on yılın taze ölümleri için yoğunluk yüzeyi, hücre sayımı ve bölge–ay takvimi çıkarılır. Seçilen bölge ve aylar 2000–14’te sınanır. Regresyon 2000–2019 ile kurulup 2020–2024’te denenir.

- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** `hotspots_*.csv`, `corridor_month.csv`, `hotspot_check.csv`, `forecast_mae.csv`, F15–F16
- **Sonuç:** Üç bölge %63; yalnızca yaz ayları %37. Tahmin 338, gerçek 343; aylık hata 2,98.
- **Denetim:** Desen, seçimde kullanılmayan yıllarda da %38.

#### 18 – classification.py

**Amaç.** Yer ve zamana bakarak ölümün sıcaktan olup olmadığı anlaşılır mı?

**Nasıl çalışır?** Nedeni bilinen 1.464 taze ölüm kullanılır. Sayısal bilgiler ölçeklenir, arazi türü one-hot kodlanır. Dört algoritmanın ayarı yalnızca eğitim verisinde, beş katlı çapraz doğrulamayla seçilir. Basit kural da eğitim yıllarından çıkarılır.

- **Girdi:** `deaths_features.csv`
- **Çıktı:** `classification_results.csv`, `classification_vs_rule.csv`, `logistic_coefficients.csv`, F19
- **Sonuç:** Basit kural %77,8; algoritmalar %71–74.
- **Denetim:** Aynı toplu olayın kurbanları aynı parçada tutulur.

#### 19 – clustering.py

**Amaç.** Bölgeler insan eliyle çizilmiş; verinin kendi grupları var mı?

**Nasıl çalışır?** Koordinatlar kilometreye çevrilir. K-Means 2–12 küme için, DBSCAN 12 ayar için denenir. Kararlılık %80’lik alt örneklemlerle ölçülür. Bölgelerin aylık profilleri kosinüsle karşılaştırılır.

- **Girdi:** `deaths_features.csv`
- **Çıktı:** `kmeans_*.csv`, `dbscan_grid.csv`, `corridor_similarity.csv`, F20–F21
- **Sonuç:** Beş geniş küme, orta güçte ayrım (0,465).
- **Denetim:** Aynı alandaki rastgele noktalarla karşılaştırılır (0,377).

### 5.6 Görselleştirme (16, 20, 21)

#### 16 – slide_figures.py

**Amaç.** Analiz şekilleri perdede okunmayacak kadar ayrıntılı.

**Nasıl çalışır?** Ana sonuçlar büyük yazı ve sade tasarımla yeniden çizilir; yeni hesap yapılmaz.

- **Girdi:** `monthly_features.csv`, `deaths_features.csv`, PCA tabloları
- **Çıktı:** G01–G10
- **Sonuç:** Harita, mevsim, profil, zaman, esneklik ve tahmin grafikleri.

#### 20 – slide_figures_ek.py

**Amaç.** İlişki ve dönem haritalarının okunur sürümü gerekti.

**Nasıl çalışır?** Saçılım, dönem haritaları ve yoğunluk haritası büyük yazıyla çizilir.

- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** G16–G18
- **Sonuç:** Üç ek grafik.

#### 21 – context_figures.py

**Amaç.** Taze ölüm kavramını ve dış etkenleri görselle anlatmak gerekti.

**Nasıl çalışır?** Bulunma süresine göre nedeni belirsiz payı hesaplanır ve çizilir; dış olayların zaman çizelgesi, bölge payları ve Tucson Sektörü’nün konumu hazırlanır.

- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** `undetermined_by_pmi.csv`; G06, G07, G16, G19–G21
- **Sonuç:** Nedeni belirsiz payı, bir günden az sürede bulunanlarda %2, 6–8 aydan geç bulunanlarda %98.

**`_plot_style.py`.** Grafiklerin ortak renk, yazı ve kaydetme ayarlarını tutar. 17–22 numaralı programlar bunu çağırır; tek başına sonuç üretmez.

## 6. Ayrıntılı sonuçlar

### 6.1 Yıllık tablo

| Mali yıl | Yakalama | Bütün ölümler | Taze ölüm | 10.000 yakalamada taze ölüm |
|:---------|:---------|:--------------|:----------|:----------------------------|
| 2000     | 616.346  | 72            | 56        | 0,9                         |
| 2001     | 449.675  | 76            | 55        | 1,2                         |
| 2002     | 333.648  | 147           | 88        | 2,6                         |
| 2003     | 347.263  | 153           | 76        | 2,2                         |
| 2004     | 491.771  | 188           | 109       | 2,2                         |
| 2005     | 439.079  | 204           | 105       | 2,4                         |
| 2006     | 392.074  | 175           | 97        | 2,5                         |
| 2007     | 378.239  | 214           | 111       | 2,9                         |
| 2008     | 317.696  | 164           | 84        | 2,6                         |
| 2009     | 241.673  | 189           | 102       | 4,2                         |
| 2010     | 212.202  | 224           | 107       | 5,0                         |
| 2011     | 123.285  | 177           | 56        | 4,5                         |
| 2012     | 120.000  | 176           | 49        | 4,1                         |
| 2013     | 120.939  | 196           | 49        | 4,1                         |
| 2014     | 87.915   | 131           | 20        | 2,3                         |
| 2015     | 63.397   | 149           | 29        | 4,6                         |
| 2016     | 64.891   | 152           | 39        | 6,0                         |
| 2017     | 38.657   | 147           | 17        | 4,4                         |
| 2018     | 52.172   | 126           | 25        | 4,8                         |
| 2019     | 63.490   | 136           | 24        | 3,8                         |
| 2020     | 66.076   | 201           | 55        | 8,3                         |
| 2021     | 191.232  | 238           | 82        | 4,3                         |
| 2022     | 251.984  | 179           | 62        | 2,5                         |
| 2023     | 373.625  | 186           | 76        | 2,0                         |
| 2024     | 463.567  | 167           | 68        | 1,5                         |

**Tablo 24.** Yıllara göre yakalama ve ölüm

![Şekil 10. Yıllık yakalama ve bulunma süresine göre ölümler. Gri alan Title 42 dönemidir.](../figures/slides/G04_zaman.png)

**Şekil 10.** *Yıllık yakalama ve bulunma süresine göre ölümler. Gri alan Title 42 dönemidir.*

### 6.2 Sağlamlık denemeleri

| Değişen   | Kurulum                      | Esneklik | %95 güven aralığı | Ay  |
|:----------|:-----------------------------|:---------|:------------------|:----|
| Ana model | Ana model                    | 0,51     | 0,37 – 0,64       | 300 |
| Model     | Negatif binom yerine Poisson | 0,46     | 0,33 – 0,59       | 300 |
| Model     | Mevsim için 12 ay kuklası    | 0,54     | 0,40 – 0,68       | 300 |
| Model     | Yıl ve Title 42 olmadan      | 0,50     | 0,36 – 0,64       | 300 |
| Model     | Önceki ayın geçişi           | 0,48     | 0,35 – 0,60       | 299 |
| Model     | İki ayın ortalama geçişi     | 0,51     | 0,38 – 0,64       | 299 |
| Veri      | Toplu ölümler çıkarıldı      | 0,49     | 0,36 – 0,62       | 300 |
| Veri      | Uç aylar çıkarıldı           | 0,47     | 0,34 – 0,59       | 274 |
| Veri      | Title 42 dönemi çıkarıldı    | 0,54     | 0,39 – 0,69       | 261 |
| Veri      | İlk iki yıl çıkarıldı        | 0,53     | 0,42 – 0,64       | 276 |
| Veri      | Yalnızca 2000–2010           | 0,32     | −0,06 – 0,71      | 132 |
| Veri      | Yalnızca 2011–2024           | 0,55     | 0,41 – 0,69       | 168 |
| Veri      | Yalnızca Pima ilçesi         | 0,47     | 0,35 – 0,60       | 300 |
| Tanım     | Taze ölüm: 1 günden az       | 0,53     | 0,37 – 0,68       | 300 |
| Tanım     | Taze ölüm: 3 haftadan az     | 0,43     | 0,29 – 0,57       | 300 |
| Tanım     | Taze ölüm: 5 haftadan az     | 0,37     | 0,24 – 0,49       | 300 |
| Tanım     | Yalnızca sıcaktan ölümler    | 0,52     | 0,38 – 0,66       | 300 |
| Tanım     | Sıcak dışındaki ölümler      | 0,55     | 0,35 – 0,76       | 300 |

**Tablo 25.** Esnekliğin 18 kurulumdaki değeri

Aynı sonuçların çizimi Şekil 3 içindedir.

### 6.3 Bulunma süresi ve belirsiz ölüm nedeni

| Bulunma süresi | Kayıt | Nedeni belirsiz |
|:---------------|:------|:----------------|
| 1 günden az    | 1.175 | %2              |
| 1 haftadan az  | 466   | %9              |
| 3 haftadan az  | 274   | %38             |
| 5 haftadan az  | 374   | %59             |
| 3 aydan az     | 343   | %92             |
| 6–8 aydan az   | 390   | %96             |
| 6–8 aydan çok  | 932   | %98             |

**Tablo 26.** Bulunma süresine göre nedeni belirlenemeyen kayıtlar

Tablo, taze ölüm ayrımının ikinci yararını gösterir: beden ne kadar erken bulunursa neden o kadar kolay belirleniyor. Kayıtların 213’ünde bulunma süresi bilinmediği için toplam 3.954’tür.

### 6.4 Bölge ve ay takvimi

| Bölge         | O   | Ş   | M   | N   | M   | H   | T   | A   | E   | E   | K   | A   | Toplam |
|:--------------|:----|:----|:----|:----|:----|:----|:----|:----|:----|:----|:----|:----|:-------|
| San Miguel    | 4   | 2   | 0   | 4   | 13  | 37  | 37  | 23  | 17  | 7   | 4   | 2   | 150    |
| Nogales       | 3   | 8   | 5   | 8   | 3   | 14  | 14  | 11  | 11  | 7   | 2   | 2   | 88     |
| Sasabe        | 3   | 1   | 3   | 1   | 2   | 14  | 15  | 10  | 6   | 4   | 1   | 1   | 61     |
| Cabeza Prieta | 0   | 0   | 2   | 3   | 0   | 10  | 5   | 9   | 1   | 2   | 0   | 0   | 32     |
| Bernadino     | 1   | 3   | 1   | 3   | 1   | 7   | 7   | 4   | 0   | 2   | 2   | 0   | 31     |
| Douglas       | 2   | 3   | 2   | 2   | 3   | 2   | 4   | 1   | 4   | 1   | 2   | 0   | 26     |
| Cowlick       | 0   | 1   | 1   | 2   | 2   | 2   | 3   | 4   | 6   | 1   | 1   | 0   | 23     |
| Sierra Vista  | 1   | 1   | 1   | 0   | 2   | 2   | 5   | 7   | 1   | 0   | 0   | 0   | 20     |
| Ajo           | 1   | 0   | 2   | 0   | 0   | 1   | 5   | 5   | 3   | 2   | 0   | 0   | 19     |
| Patagonia     | 1   | 0   | 1   | 1   | 2   | 2   | 2   | 2   | 0   | 1   | 2   | 3   | 17     |

**Tablo 27.** Bölge ve aya göre taze ölüm, 2015–2024

Üç bölgenin haziran–ağustos hücreleri 475 taze ölümün 175’ini içerir (%37). Bu, adı olan 11 bölge ile 12 aydan oluşan 132 hücrenin 9’udur. Tabloda ilk on bölge gösterildi.

### 6.5 Dış etkenler

| Dönem     | Gelişme                                                                                                                               | Veride görülen                           |
|:----------|:--------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------|
| 2008–2012 | Meksika’dan net göç durdu; zayıf iş piyasası, artan denetim ve düşen doğum oranı etkili sayılıyor [\[19\]](#ref-pew2012)              | Yakalama 318 binden 120 bine indi        |
| 2013–2019 | Orta Amerikalıların geçişi Güney Teksas’a kaydı [\[20\]](#ref-wolatexas); Tucson’da görevli sayısı yüksekti [\[55\]](#ref-tucsonstar) | 2014–2019’da her yıl 100 binin altında   |
| 2017      | Yeni yönetimin söylemi caydırmış olabilir [\[56\]](#ref-wola2017); kesin neden belli değil [\[57\]](#ref-pbs2017)                     | 38.657 ile en düşük yıl                  |
| 2020–2023 | Title 42; güney Arizona’da yıllık ortalama ölüm 133’ten 198’e çıktı [\[21\]](#ref-martinez2024), [\[22\]](#ref-bmi2024)               | Oran 2020’de 8,3 ile en yüksek           |
| 2023–2024 | Birçok sığınmacı sınırda kendisi teslim oldu [\[58\]](#ref-pbs2023)                                                                   | Yakalama 464 bine çıktı, oran 1,5’e indi |

**Tablo 28.** Yakalamayı etkilemiş olabilecek gelişmeler

Zamanlama uyuyor, ancak verimiz her etkenin payını ayrı ayrı ölçmez.

## 7. Kalite kontrolü

| Denetim                                                                                      | Yer    | Sonuç                                          |
|:---------------------------------------------------------------------------------------------|:-------|:-----------------------------------------------|
| PDF’te 12 ayın toplamı = belgedeki yıllık toplam                                             | 01     | 21/21 yıl                                      |
| 2020’de iki yakalama kaynağı ay ay aynı                                                      | 02     | 12/12 ay                                       |
| 2021 ve 2023 toplamları, basında yayımlanan CBP sayılarıyla aynı [\[59\]](#ref-cronkite2024) | –      | 191.232 ve 373.625                             |
| Aylık tabloda ölüm toplamı = kişi kaydı                                                      | 02     | 4.167 = 4.167                                  |
| Aylık tabloda ay sayısı                                                                      | 02     | 300                                            |
| Bütün arazi adları eşleşti                                                                   | 07     | Eşleşmeyen yok                                 |
| Arizona dışında koordinat                                                                    | 09, 22 | 0                                              |
| Yaş 0–100 dışında                                                                            | 22     | 0                                              |
| Tarih aralığı dışında kayıt                                                                  | 09, 22 | 0                                              |
| Yinelenen kayıt numarası                                                                     | 22     | 0                                              |
| Yaz aylarında soğuktan taze ölüm                                                             | 22     | 0                                              |
| Kış aylarında sıcaktan taze ölüm                                                             | 22     | 8; çoğu susuzluk, sonucu değiştirmiyor (K-047) |
| Uç değerler çıkarılınca ana ilişki                                                           | 10     | 0,68–0,72                                      |
| 17 ek kurulumda esneklik 1’e ulaştı mı?                                                      | 17     | Hayır                                          |

**Tablo 29.** Yapılan denetimler ve sonuçları

## 8. Etik ve gizlilik

Bu verinin her satırı ölmüş bir insandır. Dört ilke izlendi. Birincisi, ad ve dosya numarası ilk adımda silindi. İkincisi, kişi düzeyindeki hiçbir dosya depoya konmadı; paylaşılan tablolar toplu sayılardır. Üçüncüsü, tarafsız bir dil kullanıldı ve siyasi sonuç çıkarılmadı. Dördüncüsü, gerçek ölümler “uç değer” diye silinmedi. Veriyi kullanan herkes Humane Borders ve Pima County Adli Tıp Ofisi’ni kaynak göstermelidir.

## 9. Karar günlüğünden seçmeler ve bakım

| No           | Karar                                    | Gerekçe                                                                |
|:-------------|:-----------------------------------------|:-----------------------------------------------------------------------|
| K-002        | İlk indirilen yakalama dosyası bırakıldı | Tucson Sektörü ayrılamıyordu                                           |
| K-006        | 2000–2024 mali yılları                   | Öncesinde kayıt az, sonrasında kalıntıların bir bölümü henüz bulunmadı |
| K-007        | Adlar silindi                            | Etik                                                                   |
| K-012        | Ölüm olmayan ay 0’dır                    | Eksik değer değil, gerçek sıfır                                        |
| K-013        | Zaman analizi taze ölümlerle             | Dört ölçütün ikisi karşılanmadı                                        |
| K-015        | Robust ölçekleme                         | Uç aydan en az etkilenen yöntem                                        |
| K-021, K-045 | Yaş doldurulmadı                         | Eksiklik rastgele değil; hata 8 yıl                                    |
| K-027        | Gerçek uç değer silinmedi                | Etkisi ölçüldü, sonuç değişmedi                                        |
| K-032        | Negatif binom                            | Poisson varsayımına göre 2,66 kat yayılım                                       |
| K-038        | “Yılda %2 artış” elendi                  | Sıkı testte p = 0,055                                                  |
| K-048        | 17 ek kurulum                            | Sonucun tek bir seçime bağlı olmadığını görmek                         |
| K-050        | Üç bölge, üç ay önerisi                  | Seçimde kullanılmayan yıllarda da %38                                  |

**Tablo 30.** Sonucu en çok etkileyen kararlar

Günlüğün tamamı 48 kayıttır ve `docs/KARAR_GUNLUGU.md` dosyasındadır. **Veri güncellenince:** yeni ölüm dosyasını aynı adla koyun, yeni yakalama yıllarını ekleyin, `02_clean_and_merge.py` içindeki `FY_END` değerini değiştirin ve hattı baştan çalıştırın. Son iki yılı dikkatle yorumlayın, çünkü kalıntıların bir bölümü henüz bulunmamış olur.

## 10. Sözlük

| Terim            | İngilizcesi                | Kısa anlamı                                                                    |
|:-----------------|:---------------------------|:-------------------------------------------------------------------------------|
| Yakalama         | encounter, apprehension    | Sınır polisinin kaydettiği kişi                                                |
| Taze ölüm        | recent death               | Ölümden en çok bir hafta sonra bulunan kişi                                    |
| Bulunma süresi   | post mortem interval (PMI) | Ölümle bulunma arasındaki süre                                                 |
| Huni etkisi      | funnel effect              | Denetimin insanları ıssız rotalara yöneltmesi                                  |
| Title 42         | Title 42                   | 2020–2023’te yakalananların hızla geri gönderilmesine izin veren sağlık kuralı |
| Medyan           | median                     | Sıralanınca ortadaki değer                                                     |
| Çarpıklık        | skewness                   | Dağılımın bir yana uzaması                                                     |
| Uç değer         | outlier                    | Diğerlerinden belirgin ayrılan değer                                           |
| Ölçekleme        | scaling, normalization     | Ortak ölçeğe getirme                                                           |
| Esneklik         | elasticity                 | Biri %1 değişince ötekinin yüzde kaç değiştiği                                 |
| Güven aralığı    | confidence interval        | Tahminin yanılma payını gösteren aralık                                        |
| p değeri         | p-value                    | H0 doğruyken bu kadar uç sonucun olasılığı                                     |
| Negatif binom    | negative binomial          | Aşırı yayılımlı sayım verisi için regresyon türü                                         |
| Eğitim / test    | train / test               | Modelin öğrendiği ve sınandığı veri                                            |
| Dengeli doğruluk | balanced accuracy          | Sınıf başarılarının ortalaması                                                 |
| Silhouette       | silhouette                 | Kümelerin ne kadar ayrı olduğunu gösteren ölçü                                 |

**Tablo 31.** Terimler

# Kaynakça

<a id="ref-cornelius2001"></a>**[1]** W. A. Cornelius, “Death at the Border: Efficacy and Unintended Consequences of US Immigration Control Policy”, *Population and Development Review*, c. 27, sy 4, ss. 661-685, 2001, doi: [10.1111/j.1728-4457.2001.00661.x](https://doi.org/10.1111/j.1728-4457.2001.00661.x).


<a id="ref-chambers2021"></a>**[2]** S. N. Chambers, G. A. Boyce, S. Launius, ve A. Dinsmore, “Mortality, Surveillance and the Tertiary ‘Funnel Effect’ on the U.S.-Mexico Border: A Geospatial Modeling of the Geography of Deterrence”, *Journal of Borderlands Studies*, c. 36, sy 3, ss. 443-468, 2021.


<a id="ref-bansak2022"></a>**[3]** C. Bansak, A. H. Blanco, ve M. Coon, “Border Fencing, Migrant Flows, and Crossing Deaths”, *AEA Papers and Proceedings*, c. 112, ss. 381-385, 2022, doi: [10.1257/pandp.20221023](https://doi.org/10.1257/pandp.20221023).


<a id="ref-bansak2024"></a>**[4]** C. Bansak, A. H. Blanco, M. Coon, ve S. Dieringer, “Border Walls and Death on the US–Mexico Border: A Hot-Spot Analysis of the Impact of the Secure Fences Act in Arizona”, The Center for Growth and Opportunity, Utah State University, 2024. Erişim adresi: <https://www.thecgo.org/research/border-walls-and-death-on-the-us-mexico-border-a-hot-spot-analysis-of-the-impact-of-the-secure-fences-act-in-arizona/>


<a id="ref-ogis"></a>**[5]** Humane Borders ve Pima County Office of the Medical Examiner, “Arizona OpenGIS Initiative for Deceased Migrants (veri seti)”. Erişim adresi: <https://www.humaneborders.org/migrant-death-mapping>


<a id="ref-gao2022"></a>**[6]** U.S. Government Accountability Office, “Southwest Border: CBP Should Improve Data Collection, Reporting, and Evaluation for the Missing Migrant Program (GAO-22-105053)”, GAO, 2022. Erişim adresi: <https://www.gao.gov/products/gao-22-105053>


<a id="ref-cbppdf"></a>**[7]** U.S. Customs and Border Protection, “U.S. Border Patrol Total Apprehensions by Month, FY 2000 – FY 2020 (veri seti, PDF)”. Erişim adresi: <https://www.cbp.gov/newsroom/stats>


<a id="ref-tidytuesday"></a>**[8]** Data Science Learning Community, “TidyTuesday, 26 Kasım 2024: U.S. Customs and Border Protection Encounter Data, FY 2020 – FY 2024 (veri seti)”. 2024. Erişim adresi: <https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-11-26>


<a id="ref-little2019"></a>**[9]** R. J. A. Little ve D. B. Rubin, *Statistical Analysis with Missing Data*, 3. bs. Wiley, 2019.


<a id="ref-spearman1904"></a>**[10]** C. Spearman, “The Proof and Measurement of Association between Two Things”, *The American Journal of Psychology*, c. 15, sy 1, ss. 72-101, 1904.


<a id="ref-kruskal1952"></a>**[11]** W. H. Kruskal ve W. A. Wallis, “Use of Ranks in One-Criterion Variance Analysis”, *Journal of the American Statistical Association*, c. 47, sy 260, ss. 583-621, 1952.


<a id="ref-cramer1946"></a>**[12]** H. Cramér, *Mathematical Methods of Statistics*. Princeton University Press, 1946.


<a id="ref-cameron2013"></a>**[13]** A. C. Cameron ve P. K. Trivedi, *Regression Analysis of Count Data*, 2. bs. Cambridge University Press, 2013.


<a id="ref-newey1987"></a>**[14]** W. K. Newey ve K. D. West, “A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix”, *Econometrica*, c. 55, sy 3, ss. 703-708, 1987.


<a id="ref-pandas"></a>**[15]** W. McKinney, “Data Structures for Statistical Computing in Python”, içinde *Proc. 9th Python in Science Conference*, 2010, ss. 56-61.


<a id="ref-scipy"></a>**[16]** P. Virtanen, R. Gommers, T. E. Oliphant, *vd.*, “SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python”, *Nature Methods*, c. 17, ss. 261-272, 2020.


<a id="ref-statsmodels"></a>**[17]** S. Seabold ve J. Perktold, “Statsmodels: Econometric and Statistical Modeling with Python”, içinde *Proc. 9th Python in Science Conference*, 2010, ss. 92-96.


<a id="ref-sklearn"></a>**[18]** F. Pedregosa, G. Varoquaux, A. Gramfort, *vd.*, “Scikit-learn: Machine Learning in Python”, *Journal of Machine Learning Research*, c. 12, ss. 2825-2830, 2011.


<a id="ref-pew2012"></a>**[19]** Pew Research Center, “Net Migration from Mexico Falls to Zero—and Perhaps Less”. 2012. Erişim adresi: <https://www.pewresearch.org/race-and-ethnicity/2012/04/23/net-migration-from-mexico-falls-to-zero-and-perhaps-less/>


<a id="ref-wolatexas"></a>**[20]** WOLA, “Migrants, increasingly non-Mexican, are arriving in Texas—and frequently dying in remote areas”. Erişim adresi: <https://www.wola.org/?p=4629>


<a id="ref-martinez2024"></a>**[21]** D. E. Martínez, S. Chambers, G. Boyce, ve J. Slack, “Impeding Access to Asylum: Title 42 ‘Expulsions’ and Migrant Deaths in Southern Arizona”, *Journal on Migration and Human Security*, c. 12, sy 3, ss. 182-203, 2024, doi: [10.1177/23315024241256642](https://doi.org/10.1177/23315024241256642).


<a id="ref-bmi2024"></a>**[22]** Binational Migration Institute, University of Arizona, “Migrant Deaths in Southern Arizona: One-Pager”. 2024. Erişim adresi: <https://bmi.arizona.edu/sites/bmi.arizona.edu/files/2024-10/Arizona-One-Pager.pdf>


<a id="ref-hill1965"></a>**[23]** A. B. Hill, “The Environment and Disease: Association or Causation?”, *Proceedings of the Royal Society of Medicine*, c. 58, sy 5, ss. 295-300, 1965.


<a id="ref-numpy"></a>**[24]** C. R. Harris, K. J. Millman, S. J. van der Walt, *vd.*, “Array Programming with NumPy”, *Nature*, c. 585, ss. 357-362, 2020.


<a id="ref-matplotlib"></a>**[25]** J. D. Hunter, “Matplotlib: A 2D Graphics Environment”, *Computing in Science & Engineering*, c. 9, sy 3, ss. 90-95, 2007.


<a id="ref-pdfplumber"></a>**[26]** J. Singer-Vine, “pdfplumber (yazılım)”. Erişim adresi: <https://github.com/jsvine/pdfplumber>


<a id="ref-cbpsbo"></a>**[27]** U.S. Customs and Border Protection, “Southwest Land Border Encounters, FY 2020 – FY 2026 (veri seti; incelendi, analizde kullanılmadı)”. Erişim adresi: <https://www.cbp.gov/newsroom/stats/southwest-land-border-encounters>


<a id="ref-iom"></a>**[28]** International Organization for Migration, “Missing Migrants Project (veri seti; yalnızca bağlam ve karşılaştırma için)”. Erişim adresi: <https://missingmigrants.iom.int>


<a id="ref-census"></a>**[29]** U.S. Census Bureau, “Cartographic Boundary Files (harita sınırları)”. Erişim adresi: <https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html>


<a id="ref-naturalearth"></a>**[30]** Natural Earth, “Free vector and raster map data (harita verisi)”. Erişim adresi: <https://www.naturalearthdata.com>


<a id="ref-ders"></a>**[31]** Piri Reis Üniversitesi, “BIP2039 Veri Analitiği ders anlatımları”. Piri Reis Üniversitesi Meslek Yüksekokulu, 2026.


<a id="ref-packt2017"></a>**[32]** P. Vo.T.H, M. Czygan, A. Kumar, ve K. Raman, *Python: Data Analytics and Visualization*. Packt Publishing, 2017.


<a id="ref-dummies2024"></a>**[33]** J. A. Hyman *vd.*, *Data Analytics & Visualization All-in-One For Dummies*. John Wiley & Sons, 2024.


<a id="ref-shapiro1965"></a>**[34]** S. S. Shapiro ve M. B. Wilk, “An Analysis of Variance Test for Normality (Complete Samples)”, *Biometrika*, c. 52, sy 3/4, ss. 591-611, 1965.


<a id="ref-dagostino1973"></a>**[35]** R. D’Agostino ve E. S. Pearson, “Tests for Departure from Normality”, *Biometrika*, c. 60, sy 3, ss. 613-622, 1973.


<a id="ref-tukey1977"></a>**[36]** J. W. Tukey, *Exploratory Data Analysis*. Addison-Wesley, 1977.


<a id="ref-iglewicz1993"></a>**[37]** B. Iglewicz ve D. C. Hoaglin, *How to Detect and Handle Outliers*. ASQC Quality Press, 1993.


<a id="ref-obrien2007"></a>**[38]** R. M. O’Brien, “A Caution Regarding Rules of Thumb for Variance Inflation Factors”, *Quality & Quantity*, c. 41, sy 5, ss. 673-690, 2007.


<a id="ref-jolliffe2002"></a>**[39]** I. T. Jolliffe, *Principal Component Analysis*, 2. bs. Springer, 2002.


<a id="ref-mann1947"></a>**[40]** H. B. Mann ve D. R. Whitney, “On a Test of Whether one of Two Random Variables is Stochastically Larger than the Other”, *The Annals of Mathematical Statistics*, c. 18, sy 1, ss. 50-60, 1947.


<a id="ref-breusch1979"></a>**[41]** T. S. Breusch ve A. R. Pagan, “A Simple Test for Heteroscedasticity and Random Coefficient Variation”, *Econometrica*, c. 47, sy 5, ss. 1287-1294, 1979.


<a id="ref-akaike1974"></a>**[42]** H. Akaike, “A New Look at the Statistical Model Identification”, *IEEE Transactions on Automatic Control*, c. 19, sy 6, ss. 716-723, 1974.


<a id="ref-wald1940"></a>**[43]** A. Wald ve J. Wolfowitz, “On a Test Whether Two Samples are from the Same Population”, *The Annals of Mathematical Statistics*, c. 11, sy 2, ss. 147-162, 1940.


<a id="ref-ljung1978"></a>**[44]** G. M. Ljung ve G. E. P. Box, “On a Measure of Lack of Fit in Time Series Models”, *Biometrika*, c. 65, sy 2, ss. 297-303, 1978.


<a id="ref-silverman1986"></a>**[45]** B. W. Silverman, *Density Estimation for Statistics and Data Analysis*. Chapman and Hall, 1986.


<a id="ref-cover1967"></a>**[46]** T. Cover ve P. Hart, “Nearest Neighbor Pattern Classification”, *IEEE Transactions on Information Theory*, c. 13, sy 1, ss. 21-27, 1967.


<a id="ref-cortes1995"></a>**[47]** C. Cortes ve V. Vapnik, “Support-Vector Networks”, *Machine Learning*, c. 20, sy 3, ss. 273-297, 1995.


<a id="ref-brodersen2010"></a>**[48]** K. H. Brodersen, C. S. Ong, K. E. Stephan, ve J. M. Buhmann, “The Balanced Accuracy and Its Posterior Distribution”, içinde *Proc. 20th International Conference on Pattern Recognition*, 2010, ss. 3121-3124.


<a id="ref-efron1993"></a>**[49]** B. Efron ve R. J. Tibshirani, *An Introduction to the Bootstrap*. Chapman and Hall, 1993.


<a id="ref-macqueen1967"></a>**[50]** J. MacQueen, “Some Methods for Classification and Analysis of Multivariate Observations”, içinde *Proc. Fifth Berkeley Symposium on Mathematical Statistics and Probability*, 1967, ss. 281-297.


<a id="ref-ester1996"></a>**[51]** M. Ester, H.-P. Kriegel, J. Sander, ve X. Xu, “A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise”, içinde *Proc. 2nd International Conference on Knowledge Discovery and Data Mining (KDD-96)*, 1996, ss. 226-231.


<a id="ref-rousseeuw1987"></a>**[52]** P. J. Rousseeuw, “Silhouettes: A Graphical Aid to the Interpretation and Validation of Cluster Analysis”, *Journal of Computational and Applied Mathematics*, c. 20, ss. 53-65, 1987.


<a id="ref-davies1979"></a>**[53]** D. L. Davies ve D. W. Bouldin, “A Cluster Separation Measure”, *IEEE Transactions on Pattern Analysis and Machine Intelligence*, c. PAMI–1, sy 2, ss. 224-227, 1979.


<a id="ref-hubert1985"></a>**[54]** L. Hubert ve P. Arabie, “Comparing Partitions”, *Journal of Classification*, c. 2, sy 1, ss. 193-218, 1985.


<a id="ref-tucsonstar"></a>**[55]** Arizona Daily Star, “Tucson Sektörü söyleşisi (2015 mali yılı verileri)”. Erişim adresi: <https://tucson.com/news/article_3fd54d4f-b92e-57e3-a506-cbbf0e32e58e.html>


<a id="ref-wola2017"></a>**[56]** WOLA, “What 2017’s Migration Statistics Tell Us About Border Security”. Erişim adresi: <https://www.wola.org/analysis/2017s-migration-statistics-tell-us-border-security/>


<a id="ref-pbs2017"></a>**[57]** PBS NewsHour / Associated Press, “Border arrests fall to 45-year low but deportations soar in Trump’s first year”. 2017. Erişim adresi: <https://www.pbs.org/newshour/politics/border-arrests-fall-to-45-year-low-but-deportations-soar-in-trumps-first-year>


<a id="ref-pbs2023"></a>**[58]** PBS NewsHour / Associated Press, “Border crossings surge in remote areas as Congress, White House weigh tougher restrictions”. 2023. Erişim adresi: <https://www.pbs.org/newshour/politics/border-crossings-surge-in-remote-areas-as-congress-white-house-weigh-tougher-restrictions>


<a id="ref-cronkite2024"></a>**[59]** Cronkite News, Arizona PBS, “Tucson sees most border encounters as migrants turn away from other sectors”. 2024. Erişim adresi: <https://cronkitenews.azpbs.org/2024/01/02/tucson-sees-most-border-encounters-as-migrants-turn-away-from-other-sectors/>


<a id="ref-tucson"></a>**[60]** U.S. Customs and Border Protection, “Tucson Sector Arizona”. Erişim adresi: <https://www.cbp.gov/border-security/along-us-borders/border-patrol-sectors/tucson-sector-arizona>


