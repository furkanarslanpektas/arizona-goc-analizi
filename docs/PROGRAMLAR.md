# Programlar: ne işe yarıyor, ne buldu?

`run_all.py` 22 programı numara sırasıyla çalıştırır. Her program öncekilerin ürettiği tabloyu okur.

![İşlem hattı](img/akis.png)

| Grup | Programlar | Cevapladığı soru |
|---|---|---|
| Veriyi hazırlama | 01–03 | Veri doğru mu, neyi ölçüyor? |
| Veriyi tanıma | 04–08, 22 | Dağılım nasıl, hangi yöntem uygun? |
| Uç değer ve yeni değişken | 09–12 | Hangi ay olağan dışı, hangi bilgi eksik? |
| İlişki ve regresyon | 13, 14, 17 | Geçiş ölümü ne kadar etkiliyor? |
| Tahmin ve gruplama | 15, 18, 19 | Nerede, ne zaman, ne kadar? |
| Görselleştirme | 16, 20, 21 | Sonuç nasıl anlatılır? |

Kısa sözlük: **taze ölüm** = ölümden en çok 1 hafta sonra bulunan kişi. **Mali yıl** = ekim–eylül. **Yakalama** = sınır polisinin kaydettiği kişi; geçişin yaklaşık ölçüsü.


## Veriyi hazırlama (01–03)

### 01 · `01_extract_cbp_pdf.py`

- **Amaç:** 2000–2020 yakalama sayıları yalnızca PDF olarak yayımlandı. Program tabloyu elle yazmanın getireceği hataları önler.
- **Nasıl çalışır:** Her sayfa bir mali yıldır. Program sayfadan yılı okur, “Tucson” ile başlayan satırı bulur, 12 aylık değeri ve yıllık toplamı ayırır. Ekim, kasım ve aralık bir önceki takvim yılına yazılır.
- **Girdi:** `cbp_monthly_fy2000_fy2020.pdf`
- **Çıktı:** `tucson_monthly_fy2000_fy2020.csv` (252 satır)
- **Sonuç:** 21 yılın aylık sayıları kullanılabilir bir tabloya dönüştü.
- **Denetim:** Her yılda 12 ayın toplamı belgedeki toplamla karşılaştırılır; tutmazsa program durur (21/21).

### 02 · `02_clean_and_merge.py`

- **Amaç:** Ölümler kişi kişi, yakalamalar ay ay tutulur. Karşılaştırmak için aynı takvime gelmeleri gerekir.
- **Nasıl çalışır:** Önce ad ve dosya numarası silinir. Yazım farkları giderilir, 99 yaş boş yapılır, tarih mali yıla çevrilir. Bulunma süresi sıralı değere dönüştürülür ve taze ölüm bayrağı eklenir. Kayıtlar aya göre sayılıp yakalamayla birleştirilir; ölüm olmayan ay 0 yazılır.
- **Girdi:** Ham ölüm dosyası, 01’in çıktısı, `cbp_resp_tidytuesday.csv`
- **Çıktı:** `monthly_panel.csv`; kişi düzeyindeki `deaths_clean.csv` paylaşılmaz
- **Sonuç:** 4.527 kayıttan 4.167’si 2000–2024 aralığında; 300 aylık tek tablo.
- **Denetim:** 2020’nin iki kaynakta ay ay aynı olması ve toplamların tutması denetlenir.

### 03 · `03_sensitivity_test.py`

- **Amaç:** Kayıttaki tarihin bulunma tarihi olması sonuçları bozuyor mu?
- **Nasıl çalışır:** Dört ölçüt programın başında, sonuçlardan önce yazılıdır: oran artışı iki seride de en az 3 kat; seyir uyumu ρ ≥ 0,70; ham ilişkinin aynı yönde olması; yaz payının taze ölümlerde daha yüksek olması. Ölçütler sırayla sınanır.
- **Girdi:** `monthly_panel.csv`
- **Çıktı:** `annual_sensitivity.csv`
- **Sonuç:** İkinci ve dördüncü ölçüt karşılandı, birinci ve üçüncü karşılanmadı. Zaman analizi taze ölümlere geçirildi.
- **Denetim:** Eşikler sonuç görüldükten sonra değiştirilmedi.


## Veriyi tanıma (04–08, 22)

### 04 · `04_principal_moments.py`

- **Amaç:** Hangi testin uygun olduğu dağılıma bağlıdır.
- **Nasıl çalışır:** Altı değişken için ortalama, medyan, mod, varyans, çeyrekler, çarpıklık ve basıklık hesaplanır; iki normallik testi uygulanır. Kovaryans ve korelasyon matrisleri yazdırılır.
- **Girdi:** `monthly_panel.csv`, `deaths_clean.csv`
- **Çıktı:** `principal_moments.csv`
- **Sonuç:** Hiçbir değişken normal dağılmıyor.

### 05 · `05_distribution_plots.py`

- **Amaç:** Tek bir sayı iki tepeli bir dağılımı gizleyebilir.
- **Nasıl çalışır:** Histogram, yoğunluk eğrisi, kutu grafiği ve Q–Q grafiği çizilir.
- **Girdi:** `monthly_panel.csv`, `deaths_clean.csv`
- **Çıktı:** F1–F4
- **Sonuç:** Bulunma süresi iki tepeli: insanlar ya hemen ya da aylar sonra bulunuyor.

### 06 · `06_normalization_experiment.py`

- **Amaç:** Yakalama on binlerle, ölüm onlarla ölçülüyor.
- **Nasıl çalışır:** Altı yöntem üç ölçütle karşılaştırılır: dağılımın şeklini korumak, uç aya dayanıklılık, verinin orta bölümünü ezmemek. Seçim kuralı programın başında yazılıdır.
- **Girdi:** `monthly_panel.csv`
- **Çıktı:** `normalization_experiment.csv`, F5–F6
- **Sonuç:** Robust seçildi: ölümlerde kayma 0,000; Z-score’da 0,044; Min-Max’ta 0,311.

### 07 · `07_categorical_encoding.py`

- **Amaç:** Modeller “San Miguel” gibi metinleri okuyamaz.
- **Nasıl çalışır:** Kategorilerin envanteri çıkarılır. Ölüm nedeni 7, arazi türü 7 gruba indirilir; 30’dan az kaydı olan bölgeler birleştirilir. Yaş gruplanır. Sırasız bilgiler one-hot, sıralı bilgiler sıra numarasıyla kodlanır.
- **Girdi:** `deaths_clean.csv`
- **Çıktı:** `categorical_summary.json`, `regression_dummy_columns.csv`
- **Sonuç:** 30 adet 0/1 sütunu. Yaş eksikliğinin rastgele olmadığı burada saptandı.
- **Denetim:** Eşleşmeyen arazi adı kalırsa program durur.

### 08 · `08_categorical_plots.py`

- **Amaç:** Nedeni belirsiz ölümler yıllar içinde artıyor mu?
- **Nasıl çalışır:** Yıllara göre ölüm nedeni, koruma alanı ve iskelet kalıntısı payları çizilir.
- **Girdi:** `deaths_encoded.csv`
- **Çıktı:** F7–F8
- **Sonuç:** Nedeni belirsiz payı 2000–04’te %23, 2015–19’da %76. Koruma alanı ve iskelet payı birlikte artıyor (r = 0,65).

### 22 · `22_missing_scaling_experiments.py`

- **Amaç:** “Yaşı neden doldurmadınız, neden Robust?” sorularına sayıyla cevap verir.
- **Nasıl çalışır:** Dört deney içerir: bilinen yaşların %36’sını gizleyip doldurmak (30 tekrar); sekiz ölçekleme seçeneği; dört yapay veri; altı mantık kuralı.
- **Girdi:** `deaths_features.csv`, `monthly_panel.csv`
- **Çıktı:** `missing_value_experiment.csv`, `scaling_experiment_8.csv`, `synthetic_experiment.csv`, `logic_rules.csv`, F22
- **Sonuç:** Doldurulan yaş yaklaşık 8 yıl şaşıyor. Robust dört yapay verinin üçünde en dayanıklı.
- **Denetim:** Mantık kuralları birbiriyle çelişen kayıtları arar.


## Uç değer ve yeni değişken (09–12)

### 09 · `09_outlier_analysis.py`

- **Amaç:** Tek bir uç ay modeli bozabilir.
- **Nasıl çalışır:** IQR, Z-score ve Robust Z aynı veriye uygulanır. Her ay kendi takvim ayıyla da karşılaştırılır. Aynı gün 10 km içinde en az üç ölüm varsa toplu olay sayılır; uzaklık küresel (Haversine) formülle bulunur. İmkânsız koordinat ve tarih aranır.
- **Girdi:** `monthly_panel.csv`, `deaths_encoded.csv`
- **Çıktı:** `outlier_method_comparison.csv`, `monthly_panel_outliers.csv`
- **Sonuç:** Aylık ölümde 16, 5 ve 6 ay işaretlendi. 54 kümede 218 ölüm var.
- **Denetim:** Arizona dışında koordinat ve aralık dışı tarih yok.

### 10 · `10_outlier_impact.py`

- **Amaç:** Gerçek ölümleri sessizce silmek yanlış olurdu.
- **Nasıl çalışır:** Uç değerler sınıflandırılır: hatalı, gerçek ama mevsimsel, gerçek ve bağlamsal, tek olay, toplu bulunma. Ana sonuçlar bunlar çıkarılarak yeniden hesaplanır. Kural: yön aynı ve değişim %20’den azsa sonuç dayanıklıdır.
- **Girdi:** 09’un çıktıları
- **Çıktı:** `outlier_impact.csv`, `outlier_classification.csv`, F9
- **Sonuç:** Taze ölüm ilişkisi 0,68–0,72 arasında. 54 kümenin 28’i, eski kalıntıların aynı gün bulunması.

### 11 · `11_feature_engineering.py`

- **Amaç:** Ham veride “ne kadar ıssız?” sorusunun cevabı yok.
- **Nasıl çalışır:** Sınıra ve 20 yerleşime uzaklık, mevsim, üç dönem ve iskelet bayrağı üretilir. Kişi kayıtları aya göre özetlenir; ay döngüsel kodlanır.
- **Girdi:** 09’un çıktıları
- **Çıktı:** `monthly_features.csv`
- **Sonuç:** Sınıra medyan uzaklık 42 → 34 → 28 km; yerleşime uzaklık 19 → 25 → 23 km.
- **Denetim:** Konumu güvenilmez kayıtlarda uzaklık hesaplanmaz.

### 12 · `12_pca_feature_selection.py`

- **Amaç:** Aynı bilgiyi iki kez vermek modeli kararsızlaştırır.
- **Nasıl çalışır:** Sekiz aylık ölçü Robust ölçeklenir; VIF hesaplanır, PCA uygulanır. Payları hesaplanamayan dört ay dışarıda kalır (296 ay).
- **Girdi:** `monthly_features.csv`
- **Çıktı:** `vif.csv`, `pca_*.csv`, F10
- **Sonuç:** “Nedeni belirsiz payı” çıkarıldı (VIF 5,62). İlk iki eksen bilginin %62’si.


## İlişki ve regresyon (13, 14, 17)

### 13 · `13_causal_eda_plots.py`

- **Amaç:** Test etmeden önce ilişkinin biçimini görmek gerekir.
- **Nasıl çalışır:** Zaman çizelgesi, saçılım, harita ve dönemlere göre uzaklık grafikleri çizilir.
- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** F11–F14
- **Sonuç:** Taze ölüm geçişle birlikte azalıp artıyor; bütün ölümlerde bu görünmüyor.

### 14 · `14_hypothesis_tests_regression.py`

- **Amaç:** Projenin ana sorusunu yanıtlar.
- **Nasıl çalışır:** Spearman, Kruskal–Wallis, Mann–Whitney ve ki-kare testleri uygulanır. Sonra Poisson ve negatif binom regresyon kurulur, aşırı yayılım ve AIC ile seçim yapılır. Son olarak orantılı azalma hesabıyla sağlama yapılır.
- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** `hypothesis_tests.csv`, `nb_regression_*.csv`, `proportional_counterfactual.csv`
- **Sonuç:** ρ = 0,71; **esneklik 0,51**. Orantılı olsaydı 48 beklenirdi, gerçekleşen 134.

### 17 · `17_linear_clt_randomness.py`

- **Amaç:** Kendi sonucumuzu çürütmeyi dener.
- **Nasıl çalışır:** Dört bölümü vardır: merkezi limit teoremi gösterimi, rastgelelik testleri ve Newey–West düzeltmesi, doğrusal regresyonla karşılaştırma, 17 ek kurulum.
- **Girdi:** `monthly_features.csv`, `deaths_features.csv`, `deaths_clean.csv`
- **Çıktı:** `clt.csv`, `randomness_tests.csv`, `nb_hac_check.csv`, `linear_vs_nb.csv`, `robustness_scenarios.csv`, F17–F18, F23
- **Sonuç:** 0,51 sağlam. Doğrusal model 40 ayda eksi ölüm tahmin etti. “Yılda %2 artış” elendi.


## Tahmin ve gruplama (15, 18, 19)

### 15 · `15_hotspot_forecast.py`

- **Amaç:** Analizin öneriye dönüşmesi için yer ve zaman gerekir.
- **Nasıl çalışır:** Son on yılın taze ölümleri için yoğunluk yüzeyi, hücre sayımı ve bölge–ay takvimi çıkarılır. Seçilen bölge ve aylar 2000–14’te sınanır. Regresyon 2000–2019 ile kurulup 2020–2024’te denenir.
- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** `hotspots_*.csv`, `corridor_month.csv`, `hotspot_check.csv`, `forecast_mae.csv`, F15–F16
- **Sonuç:** Üç bölge %63; yalnızca yaz ayları %37. Tahmin 338, gerçek 343; aylık hata 2,98.
- **Denetim:** Desen, seçimde kullanılmayan yıllarda da %38.

### 18 · `18_classification.py`

- **Amaç:** Yer ve zamana bakarak ölümün sıcaktan olup olmadığı anlaşılır mı?
- **Nasıl çalışır:** Nedeni bilinen 1.464 taze ölüm kullanılır. Sayısal bilgiler ölçeklenir, arazi türü one-hot kodlanır. Dört algoritmanın ayarı yalnızca eğitim verisinde, beş katlı çapraz doğrulamayla seçilir. Basit kural da eğitim yıllarından çıkarılır.
- **Girdi:** `deaths_features.csv`
- **Çıktı:** `classification_results.csv`, `classification_vs_rule.csv`, `logistic_coefficients.csv`, F19
- **Sonuç:** Basit kural %77,8; algoritmalar %71–74.
- **Denetim:** Aynı toplu olayın kurbanları aynı parçada tutulur.

### 19 · `19_clustering.py`

- **Amaç:** Bölgeler insan eliyle çizilmiş; verinin kendi grupları var mı?
- **Nasıl çalışır:** Koordinatlar kilometreye çevrilir. K-Means 2–12 küme için, DBSCAN 12 ayar için denenir. Kararlılık %80’lik alt örneklemlerle ölçülür. Bölgelerin aylık profilleri kosinüsle karşılaştırılır.
- **Girdi:** `deaths_features.csv`
- **Çıktı:** `kmeans_*.csv`, `dbscan_grid.csv`, `corridor_similarity.csv`, F20–F21
- **Sonuç:** Beş geniş küme, orta güçte ayrım (0,465).
- **Denetim:** Aynı alandaki rastgele noktalarla karşılaştırılır (0,377).


## Görselleştirme (16, 20, 21)

### 16 · `16_slide_figures.py`

- **Amaç:** Analiz şekilleri perdede okunmayacak kadar ayrıntılı.
- **Nasıl çalışır:** Ana sonuçlar büyük yazı ve sade tasarımla yeniden çizilir; yeni hesap yapılmaz.
- **Girdi:** `monthly_features.csv`, `deaths_features.csv`, PCA tabloları
- **Çıktı:** G01–G10
- **Sonuç:** Harita, mevsim, profil, zaman, esneklik ve tahmin grafikleri.

### 20 · `20_slide_figures_ek.py`

- **Amaç:** İlişki ve dönem haritalarının okunur sürümü gerekti.
- **Nasıl çalışır:** Saçılım, dönem haritaları ve yoğunluk haritası büyük yazıyla çizilir.
- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** G16–G18
- **Sonuç:** Üç ek grafik.

### 21 · `21_context_figures.py`

- **Amaç:** Taze ölüm kavramını ve dış etkenleri görselle anlatmak gerekti.
- **Nasıl çalışır:** Bulunma süresine göre nedeni belirsiz payı hesaplanır ve çizilir; dış olayların zaman çizelgesi, bölge payları ve Tucson Sektörü’nün konumu hazırlanır.
- **Girdi:** `monthly_features.csv`, `deaths_features.csv`
- **Çıktı:** `undetermined_by_pmi.csv`; G06, G07, G16, G19–G21
- **Sonuç:** Nedeni belirsiz payı, bir günden az sürede bulunanlarda %2, 6–8 aydan geç bulunanlarda %98.


## Ortak dosya

`_plot_style.py`: grafiklerin ortak renk, yazı ve kaydetme ayarları. Tek başına sonuç üretmez.
