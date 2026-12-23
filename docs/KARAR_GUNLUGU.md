# Karar Günlüğü — Arizona Göçmen Ölümleri × Tucson Sektörü Yakalamaları

Her kayıt: **Karar → Neden → Alternatifler → Sık sorulan soru**

## K-001 · Veri kaynakları (16.11.2026)
- **Karar:** Ölümler = Humane Borders / Pima County OME (OGIS, 4.527 kayıt, 1981–Eki 2026). Yakalamalar = CBP Tucson Sektörü (FY2000–2020 PDF + FY2020–2024 AOR CSV). IOM = yalnızca bağlam ve çapraz doğrulama.
- **Neden:** Ölüm ve payda (yakalama) aynı coğrafyadan, aylık eşleşebilir.
- **Alternatif:** Yalnız IOM (2014'te başlıyor, payda yok) → reddedildi.

## K-002 · İndirilen "sbo-encounters" dosyaları ana analizde kullanılmayacak
- **Neden:** Bu dosyalarda sektör (Area of Responsibility) sütunu yok; tüm güney sınırının toplamı. Tucson'u ayıramıyoruz.
- **Yerine:** CBP "nationwide-encounters-…-aor.csv" (TidyTuesday 2024-11-26 kopyası, FY2020–2024). Doğrulama: Tucson FY2021 = 191.232, FY2023 = 373.625 → Cronkite News'teki CBP rakamlarıyla birebir aynı.
- **Sık sorulan soru:** "Veriyi indirdik ama amaca uygun değildi (relevance). Doğru granülerlikteki dosyayı bulup bağımsız bir kaynakla doğruladık."

## K-003 · PDF'ten tablo çıkarma doğrulaması
- **Karar:** Her mali yıl için 12 ayın toplamı PDF'teki "Yearly Total" ile karşılaştırıldı (21/21 yıl eşit). FY2020 = 66.076 hem PDF'te hem AOR CSV'de aynı.
- **Neden:** Reproducibility + veriye güven (veracity).

## K-004 · Mali yıl → takvim ayı
- CBP mali yılı Ekim'de başlar (FY2000 Ekim = 1999-10). Birleştirme anahtarı takvim yıl-ay olacak.

## K-005 · Tanım kırılması (Mart 2020)
- Mart 2020'den itibaren "encounters" = Title 8 yakalama + Title 42 sınır dışı. Kayıtlara `definition` sütunu eklendi. Analizde dönemler ayrı ele alınacak / kukla değişken.

## K-006 · Analiz dönemi FY2000–FY2024 — ✅ ONAYLANDI (16.11)
- 2000 öncesi kayıt pratiği farklı (yılda <25 kayıt → 2000'de 75). 2025–26: kalıntıların bir kısmı henüz bulunmadı (completeness).
- Sonuç: 4.527 → 4.167 kayıt. sbo-encounters ve CBP FY2025–26 dosyalarına artık ihtiyaç yok.

## K-007 · Etik — ✅ ONAYLANDI: isimler gizli kalır
- `Name` ve `ML Number` (adli tıp dosya no., kişiye geri götürülebilir) silindi; yerine sıra no. `record_id`.
- Yalnızca toplu bilgi olarak `identified` (kimliği belirlendi mi: True/False) tutuldu — isim içermez.

## K-008 · Tutarsızlık düzeltme
- İlçe: Pima/PIMA → Pima (Title Case). Ölüm nedeni: "Other injury" → "Other Injury".
- Alternatif: elle eşleme tablosu → gereksiz, tek kural yetti.

## K-009 · Yaş outlier'ları (hatalı değer ile gerçek uç değer)
- 99 yaş: iskelet kalıntısında yaş bu kesinlikte belirlenemez → "bilinmiyor" kodu → NaN (hatalı değer).
- 0 yaş (4 kayıt): cenin/ölü doğum, adli tıp açıklamasıyla doğrulandı → GERÇEK ama nadir → korundu + bayrak.
- Sık sorulan soru: "Outlier'ı atmadan önce kaydın kendisine baktık; biri kod, diğerleri gerçek."

## K-010 · Tarih ve PMI
- Reporting Date = bulunma tarihi. PMI kategorileri sıralı değişkene çevrildi; PMI ≤ 1 hafta = "taze ölüm" (tarihi güvenilir).

## K-011 · Kaynak geçişi doğrulaması
- FY2020 Tucson: PDF ve AOR CSV 12/12 ay birebir aynı (kodda assert).

## K-012 · Ölüm olmayan aylar = 0 (eksik değil)
- Panelde ölüm kaydı olmayan ay "missing" değil, gerçek sıfır. Eksik değer analizinde önemli bir ayrım.
- Title 42 dönemi (Mar 2020 – May 2023) bayrak sütunu olarak eklendi.

## K-013 · Duyarlılık testi — ❌ 2/4 ölçüt KALDI → ana analiz yöntemi değişmeli
Ölçütler sonuçlardan ÖNCE yazıldı (src/03_sensitivity_test.py).
- Ö1 KALDI: oran artışı tüm=8,4x, taze=2,6x (eşik 3x)
- Ö2 GEÇTİ: ρ=0,83 · Ö3 KALDI: r(ölüm, yakalama) tüm=−0,14, taze=+0,64 · Ö4 GEÇTİ: yaz payı %42 → %54
- Yorum: Taze ölüm payı 2000–04 %60 → 2015–19 %19. Bulunan kalıntılar giderek eskimiş. "Ölümler yakalamalarla birlikte düşmedi" bulgusunun bir kısmı bulunma gecikmesinden kaynaklanıyor olabilir.
- Sık sorulan soru: "Kendi koyduğumuz ölçütle test ettik, kaldı, eşiği sonradan değiştirmedik; yöntemi değiştirdik."
- ✅ KARAR (16.11): **Seçenek A** — iki seri yan yana. Zaman/sebep–sonuç analizi = taze ölümler; toplam yük ve mekânsal analiz = tüm ölümler; "kalıntılar eskiyor" ayrı bulgu.

## K-014 · Principal moments → hiçbir değişken normal değil (src/04, figures F1–F4)
- Yakalama çarpıklık 1,14; ölüm (tümü) 1,80 / basıklık 5,62; taze ölüm 2,04; ölüm/10bin 1,76. Shapiro ve D'Agostino p < 0,001 (hepsi).
- Yaş: çarpıklık 0,51, basıklık 0,03 — Q-Q'da normale en yakın; ama n = 2.663 olduğunda Shapiro küçük sapmaları bile "anlamlı" bulur → karar Q-Q + çarpıklık/basıklık ile birlikte verildi (testin örneklem büyüklüğüne duyarlılığı).
- PMI basıklık −1,60 → çift tepeli (taze vs iskelet). Mod (= <1 gün) tek başına yanıltıcı (F3).
- Ortalama yanıltır: aylık yakalama ortalaması 21.003; 300 ayın yalnızca 27'si bu değerin ±%10'unda; üç rejim (medyan 29.504 / 5.906 / 21.628) (F4).
- Kovaryans: yakalama–ölüm cov = −4.879 (birimlere bağlı, büyüklüğü yorumlanamaz; yalnız işareti) → korelasyon ve ölçekleme gerekçesi.
- Uyarı: yakalama ile "ölüm/10bin yakalama" arasındaki ρ = −0,81 kısmen matematiksel bağdır (yakalama paydada) → sebep–sonuç kanıtı olarak KULLANILMAYACAK.

## K-015 · Normalizasyon yöntemi = Robust (medyan / IQR) (src/06, F5–F6)
Önceden yazılan kural: normallik yok → Z-score elenir; log dağılımı bozar → normalizasyon olarak kullanılmaz; kalanlardan uç değere en dayanıklı olan seçilir.
| Yöntem | Şekli korur | Uç ay çıkarılınca kayma (yakalama / ölüm) | Karar |
|---|---|---|---|
| Min-Max | ✓ | 0,061 / 0,311 | ✗ uç değere çok duyarlı |
| MaxAbs | ✓ | 0,064 / 0,311 | ✗ aynı sorun |
| Z-score | ✓ | 0,016 / 0,044 | ✗ normallik varsayımı tutmuyor |
| **Robust** | ✓ | **0,009 / 0,000** | **✓ SEÇİLDİ** |
| Log1p | ✗ (1,14 → −0,19) | — | ✗ dağılımı değiştirir  |
| Log1p→Z | ✗ | — | ✗ sık yapılan hatalı kombinasyon |
- Not: "gövde payı" ölçütü doğrusal yöntemlerde birebir aynı çıktı (doğrusal dönüşüm oranları korur) → ayırt edici değil; dürüstçe raporlanır.
- Yan bulgu: log dönüşümü yakalamalardaki iki rejimi (yüksek/düşük dönem) görünür kıldı — keşif aracı olarak değerli, ölçekleme olarak değil.
- Sık sorulan soru (K-015 devamı) ↓

## K-016 · Kategorik değişken envanteri ve encoding kuralı (src/07)
- Nominal (sırasız): cinsiyet, koridor, ilçe, arazi, ölüm nedeni → **one-hot**. Ordinal (sıralı): konum hassasiyeti, ceset durumu/PMI, yaş grubu → **sırayı koruyan tamsayı**. İkili: kimlik durumu, taze ölüm → **0/1**.
- Nadir kategori kuralı (önceden): < 30 kayıt → "Diğer". Gerekçe: çok küçük gruplardan genelleme yapılamaz.
- Yanlış yöntem gösterildi: koridorlara 0–12 numara verilirse "ortalama koridor = 7,37 → Nogales" gibi anlamsız sonuç çıkar (sıra yokken sıra uydurmak).
- Regresyon için her gruptan bir referans seviye düşüldü (kukla değişken tuzağı / çoklu doğrusallık). Referans = en sık seviye (erkek, Belirlenemedi, Kabile arazisi, San Miguel) — alfabetik ilk değil, çünkü katsayılar "en tipik duruma göre fark" olarak okunur. 30 one-hot sütun → regresyonda 26.

## K-017 · Ölüm nedeni: 19 seviye → 7 grup
- "Skeletal Remains" bir neden değil, nedenin belirlenemediğini söyler → "Belirlenemedi" (Undetermined, Pending ile birlikte).
- "Exposure", adli tıbbın yazdığı metinden (OME COD) sıcak/soğuk/belirtilmemiş diye ayrıldı: HYPERTHERMIA/HEAT/DEHYDRATION → sıcak (1.353), HYPOTHERMIA → soğuk (69). Metinden yeni değişken üretmek = feature engineering.

## K-018 · Arazi yönetimi: 23 seviye → 7 arazi türü
- Kabile, federal koruma alanı (refuge/national monument), askeri, federal çok amaçlı (BLM/USFS), eyalet/yerel, özel, bilinmiyor/taşınmış (adli tıp ofisi = kayıt yeri, ölüm yeri değil).

## K-019 · Koridor: Yuma (13) ve Undetermined (5) → "Diğer"

## K-020 · Konum hassasiyeti ordinal: GPS 100 m = 1 … belirsiz tarif 15 km = 4
- "Taşınmış" ve "tarif yok" (70 kayıt) sıralanamaz → NaN + `location_unreliable` bayrağı; mekânsal analizde dışlanacak.

## K-021 · Yaş: eksiklik RASTGELE DEĞİL → ortalama ile doldurulmadı
- Yaş eksikliği: kimliği belirlenmeyenlerde %98,6, belirlenenlerde %2,5. Yaş, kimlik tespitiyle birlikte öğreniliyor.
- Ortalama (31,5) ile doldurmak 1.504 kimliksiz kişiye "kimliği bilinenlerin yaşını" verir → yanlılık. Karar: "Bilinmiyor" ayrı kategori; yaş analizleri yalnızca kimliği belirlenenlerle yapılır ve sınırlama olarak yazılır.
- Binning : 0–17, 18–29, 30–44, 45+ ve Bilinmiyor.
- Sık sorulan soru: "Eksik değeri doldurmadan önce NEDEN eksik olduğuna baktık."

## K-022 · Kategorik bulgular (F7–F8)
- "Belirlenemedi" payı %23 (FY2000–04) → %76 (FY2015–19) → %62 (FY2020–24).
- Federal koruma alanlarındaki ölüm payı %11 → %34 (FY2015–19). Yıllık iskelet payı ile r = 0,65.
- Yorum (kanıt değil): ölümler ıssız alanlara kaymış olabilir (huni etkisi ile tutarlı) ya da arama çabası değişmiş olabilir.
- FY2001 sıçraması: 23.05.2001'de federal koruma alanında aynı gün 14 ölüm → tek bir toplu ölüm olayı. Outlier adımında "gerçek ama olay kaynaklı outlier" örneği olarak incelenecek.

## K-023 · Outlier tespit yöntemleri karşılaştırması (src/09)
Kurallar önceden: IQR (1,5×IQR), Z-score (|z|>3), Robust Z (medyan/MAD, |z|>3,5).
| Değişken | IQR | Z | Robust Z | Z'nin kaçırdığı |
|---|---|---|---|---|
| Aylık ölüm (tümü) | 16 | 5 | 6 | 11 |
| Aylık ölüm (taze) | 15 | 7 | 18 | 11 |
| Ölüm/10bin | 26 | 7 | 21 | 19 |
| Yaş | 27 | 16 | 2 | 11 |
- Z-score sistematik olarak az yakaladı: uç değerler ortalamayı ve std'yi şişirip kendilerini "normal" gösteriyor (maskeleme). Veri normal olmadığı için bu beklenen sonuç → Z-score outlier tespitinde de kullanılmayacak.
- Ana yöntem: IQR (dağılımdan bağımsız) + Robust Z (doğrulama).

## K-024 · Bağlamsal outlier: aynı takvim ayına göre robust z ('Kasımda 30°C')
- Temmuz 2005 (69 ölüm, verinin en uç ayı): 3 global yöntemin hepsi işaretledi, ama Temmuz'lar arasında robust z = 3,2 < 3,5 → yazın içinde olağan bir uç. Korundu.
- Ocak 2007 (7 taze), Ocak 2010 (8 taze; 6'sı hipotermi), Mart 2006 (13 taze; 5 soğuk) → global yöntemler görmedi, bağlam yakaladı. Gerçek hava olayları → korundu + bayrak.
- Sık sorulan soru: "Aynı sayı Temmuz'da normal, Ocak'ta anomali olabilir; bu yüzden her ayı kendi takvim ayıyla karşılaştırdık."

## K-025 · Toplu ölüm olayları: aynı gün + 10 km içinde ≥ 3 ölüm → 54 küme, 218 ölüm (%5,2)
- Kümeler ikiye ayrıldı (bulgunun kendisi): 26 GERÇEK toplu ölüm (taze; 108 ölüm; 20'si trafik/şiddet/kaza) ve 28 BULUNMA kümesi (eski kalıntılar aynı gün bulunmuş; 110 ölüm).
- Bulunma kümesi ölüm zamanını değil ARAMA zamanını gösterir → "arama çabası değişti" alternatif açıklamasının (B) somut izi.
- 23.05.2001: 15 ölüm kaydı, 12'si aynı 10 km'lik kümede (federal koruma alanı, sıcak maruziyeti).

## K-026 · İmkânsız değerler: Arizona dışı koordinat 0, boş koordinat 0, aralık dışı tarih 0. Tek hatalı değer yaş 99'du (K-009).

## K-027 · Karar: hiçbir GERÇEK outlier silinmedi; bayraklandı + etki testi (src/10)
Kural (önceden): çıkarınca yön aynı ve değişim < %20 → dayanıklı.
| Sonuç | Toplu ölümler hariç | Tüm kümeler hariç | Global outlier aylar hariç | Dayanıklı? |
|---|---|---|---|---|
| ρ(yakalama, taze ölüm) = 0,71 | %3,8 | %3,8 | %1,0 | ✓ |
| Oran artışı – tümü = 8,4x | %6,1 | %4,3 | %16,6 | ✓ |
| Oran artışı – taze = 2,6x | %7,7 | %6,3 | %14,3 | ✓ |
| ρ(yakalama, tüm ölüm) = 0,14 | %28,5 | %36,1 | %304 (işaret döndü) | ✗ |
- Ana bulgular dayanıklı. ρ(yakalama, tüm ölüm) sıfıra yakın ve kırılgan → bulgu olarak KULLANILMAYACAK (sıfıra yakın bir değerin yüzde değişimi de zaten şişer; kuralı sonradan değiştirmedik, yorumladık).
- "Global outlier ayları sil" senaryosu gerçek ölümleri veriden atıyor → en çok bozan senaryo bu oldu. Silmek yerine dayanıklı yöntem (medyan, Spearman) kullanmanın gerekçesi.
- Ortalama aylık ölüm outlier'sız %10,7 düşüyor; medyan hiç değişmiyor (12,0) → ortalamanın uç değerlerden ne kadar etkilendiğinin sayısal örneği.

## K-028 · Outlier sınıflandırması 
| Sınıf | Örnek | Karar |
|---|---|---|
| Hatalı/imkânsız | Yaş 99 (iskelet) | NaN |
| Gerçek, mevsimsel uç | Temmuz 2005 | Korundu |
| Gerçek, bağlamsal | Ocak 2007/2010, Mart 2006 (soğuk) | Korundu + bayrak |
| Gerçek, tek olay | 26 toplu ölüm (108 kişi) | Korundu + duyarlılık |
| Arama artefaktı | 28 bulunma kümesi (110 kalıntı) | Korundu, yorumda ayrıldı |
| Gerçek ama temsil edici değil | Yaş 60–70 (22 kişi) | Korundu |

- Sık sorulan soru (K-015): "Normallik testini önce yaptık, Z-score'u o yüzden eledik; altı yöntemi ölçtük, en uç ay (Tem 2005, 69 ölüm) çıkarılınca Min-Max'ta diğer aylar %31 std kayarken Robust'ta kayma 0."

## K-029 · Feature engineering (src/11)
- `dist_border_km`: sınır hattına (Gadsden hattı, 4 köşe noktası) en kısa mesafe; `dist_town_km`: 20 yerleşime en kısa mesafe (ıssızlık vekili — yol verisi erişilemedi, koordinatlar yaklaşık). Konumu güvenilmez kayıtlarda hesaplanmadı (K-020). Kontrol: sınırın güneyine düşen nokta 0.
- `season` (4 mevsim) + aylık `season_sin/cos` (döngüsel kodlama: Aralık ile Ocak komşu kalır; 1–12 tamsayısı Aralık'ı Ocak'tan "en uzak" sayardı).
- `period`: 3 rejim (P1 FY2000–10 yüksek geçiş, P2 FY2011–20 düşük, P3 FY2021–24 yeniden artış) — F4'te görülen rejimlere dayanır.
- Aylık özellikler: iskelet/federal/belirsiz/sıcak payları, medyan mesafeler, zaman trendi `t`.
- Sıcaklık verisi: hava API'sine ortamdan erişilemedi → mevsim değişkenleri vekil; sınırlama olarak yazıldı.
- Beklenmedik bulgu: ölümler sınıra YAKLAŞTI (medyan 42 → 34 → 28 km), yerleşimlerden P2'de UZAKLAŞTI (19 → 25 → 23 km). "Issızlık" sınır mesafesiyle değil yerleşim mesafesi ve arazi türüyle ölçülmeli.

## K-030 · Özellik seçimi + PCA (src/12, F10)
- "Nedeni belirsiz payı" VIF = 5,62 (> 5) ve iskelet payıyla ρ = 0,83 → aynı bilgiyi taşıyor (iskeletleşmenin sonucu). Regresyonda kullanılmayacak.
- PCA (Robust ölçekli, 296 ay, 8 özellik): PC1 %35,8, PC2 %26,3, PC3 %16,3 → ilk 3 bileşen %78,4; ortalama varyans üstü bileşen sayısı 3.
- PC1 = "taze/sıcak ölüm + yüksek geçiş ↔ iskelet/belirsiz/federal alan/yerleşimden uzak" ekseni; PC2 = sınıra mesafe. P1 ayları PC1'in pozitif, P2 ayları negatif tarafında.
- Sık sorulan soru: "PCA'dan önce ölçekledik, yoksa binlerle ölçülen yakalama tek başına PC1 olurdu."

## K-031 · Hipotez testleri (src/14) — normal olmayan veri → parametrik olmayan testler
| H | Test | Sonuç | Karar |
|---|---|---|---|
| H1 | Spearman yıllık yakalama ~ taze ölüm | ρ = 0,71, p = 7×10⁻⁵ | H0 red |
| H1 | Spearman yıllık yakalama ~ tüm ölüm | ρ = 0,14, p = 0,49 | reddedilemedi |
| H1 | Spearman aylık yakalama ~ taze ölüm | ρ = 0,37, p = 5×10⁻¹¹ | H0 red |
| H2 | Kruskal-Wallis yerleşime mesafe × dönem | H = 76,2, p = 3×10⁻¹⁷ | H0 red |
| H2 | Mann-Whitney yerleşime mesafe P1 vs P2 | 19,3 → 24,8 km, p = 6×10⁻¹⁸ | H0 red |
| H2 | Kruskal-Wallis sınıra mesafe × dönem | H = 153,1 | H0 red (ama YÖN: yaklaşma) |
| H2 | Mann-Whitney yerleşime mesafe iskelet vs diğer | 24,2 vs 20,4 km, p = 4×10⁻¹⁰ | H0 red |
| H3 | Ki-kare iskelet × dönem | %22 / %43 / %40, Cramér V = 0,21 | H0 red (küçük-orta etki) |
| H3 | Ki-kare federal alan × dönem | %11 / %28 / %21, Cramér V = 0,20 | H0 red (küçük-orta etki) |
- Not: n büyük olduğunda çok küçük farklar bile "anlamlı" çıkar → etki büyüklüğü (Cramér V, medyan farkı) mutlaka birlikte raporlandı.

## K-032 · Sayım regresyonu (src/14) — Negatif Binom
- Model: ölüm ~ log(yakalama) + zaman + mevsim(sin, cos) + Title 42. Poisson aşırı yayılım 2,66 (taze) / 3,43 (tüm) → NB seçildi (AIC 1633 → 1450; 2280 → 1946).
- Taze ölüm: esneklik β = 0,51 (IRR 1,66; %95 GA 1,46–1,88) → geçiş %10 artınca taze ölüm ≈ %4,9 artar. H0: β = 1 reddedildi (z = −7,7). Sabit geçişte zaman trendi YOK (IRR 1,000, p = 0,97). Title 42 etkisi yok (p = 0,39). Yaz etkisi güçlü.
- Tüm ölüm: esneklik 0,08 (zayıf), zaman trendi yıllık +%2,0 (klasik p = 0,001). **DÜZELTME (K-038):** gecikmeli ilişkiye dayanıklı standart hatayla p = 0,055 → bu trend artık bulgu olarak KULLANILMIYOR.
- KİLİT YORUM: β < 1 olduğu için "yakalama başına ölüm" geçiş düştüğünde mekanik olarak artar: oran ∝ yakalama^(β−1) = yakalama^(−0,49). Yakalama ~10 kat düşünce oran ~3 kat artar — gözlenen 2,6 kat ile uyumlu. Oran artışının büyük kısmı ayrı bir zaman trendi değil, bu esneklikten geliyor.
- β < 1'in iki olası açıklaması (ayırt edilemiyor): (a) yakalanmadan geçenler (gotaway) arttı → payda geçişi eksik ölçüyor; (b) geçiş hacminden bağımsız bir "taban" ölüm riski var (daha riskli rotalar).

## K-033 · Bradford Hill değerlendirmesi (nedensellik — gözlemsel veri)
| Kriter | Kanıtımız | Güç |
|---|---|---|
| Güç | Taze ölüm–geçiş ρ = 0,71; dönem etkileri Cramér V ≈ 0,2 | Orta–güçlü / küçük-orta |
| Tutarlılık | Aylık ve yıllık düzeyde, 4 outlier senaryosunda, literatürle (Chambers vd. 2021; Cornelius 2001) tutarlı | Güçlü |
| Özgüllük | Ölümün çok nedeni var (sıcak, kaza, şiddet) | Zayıf |
| Zamansallık | Veri Arizona'daki denetim değişikliğinden (1999) SONRA başlıyor → politika öncesi taban yok | Zayıf |
| Doz–yanıt | Esneklik 0,51; iskelet kalıntıları yerleşimlerden daha uzakta | Orta |
| Akla yatkınlık | Sıcak fizyolojisi, uzun rota → dehidratasyon | Güçlü |
| Uyum | Taze ölümlerin %54'ü yazın; kışın hipotermi kümeleri | Güçlü |
| Deney | Doğal deney yok; Title 42 dönemi etkisiz bulundu | Yok |
| Analoji | Kaliforniya 1994–2000: Gatekeeper sonrası ölümler +%509 (Cornelius 2001) | Orta |
- Sonuç: "Geçiş hacmi → taze ölüm" ilişkisi güçlü ve tutarlı. "Denetim → ıssız rotalar → geçiş başına daha yüksek risk" zinciri akla yatkın ve tutarlı, ama bu veriyle KANITLANAMAZ (zamansallık ve deney eksik, payda sorunu).

## K-034 · Prescriptive: sıcak nokta analizi (src/15, F15)
- Taze ölümler (FY2015–24, n = 475, ölüm yeri ≈ bulunma yeri) KDE ile haritalandı. En yoğun 5 hücre (~10 km) yalnızca %9 → ölümler dağınık.
- Koridor düzeyi: San Miguel %31,6 + Nogales %18,5 + Sasabe %12,8 = %63. San Miguel'de taze ölümlerin %85'i sıcak maruziyeti, %65'i yazın.
- Öneri: kaynak (kurtarma işareti, su, yaz devriyesi, arama) nokta değil KORİDOR × MEVSİM ölçeğinde planlanmalı.

## K-035 · Predictive: tahmin modeli ve dış örneklem testi (src/15, F16)
- NB (log yakalama + mevsim), eğitim FY2000–19, test FY2020–24 (model görmedi).
- Aylık MAE: NB 2,98 · naif tüm-yıllar aynı ay ortalaması 3,10 · naif son-5-yıl 3,72. Test toplamı: gerçek 343, NB 338, naif-son5 134.
- Senaryo (eğitim esnekliği β = 0,55): geçiş ×0,12 (FY2024→FY2025'te Tucson'da gözlenen %88 düşüş düzeyi) → taze ölüm ×0,31, geçiş başına risk ×2,6.

## K-036 · Çözüm yöntemleri araştırması (literatür)
- Chambers, Boyce, Launius & Dinsmore (2021), Journal of Borderlands Studies: gözetleme kuleleri, rotalar ve kalıntı konumları arasında anlamlı ilişki (tersiyer huni etkisi).
- Cornelius (2001/2004): "prevention through deterrence" sonrası ölüm artışı.
- Bansak vd. (2024, CGO çalışma raporu): Secure Fence Act sonrası Arizona'da sıcak nokta kümeleri büyüdü.
- GAO-22-105053 (2022): Border Patrol ölüm verisini eksik topluyor (dış kurumların kayıtları dahil değil) → bizim OGIS (adli tıp) verisini seçme gerekçemiz. Ocak 2022 itibarıyla 165 kurtarma işareti, 2.500+ 911 levhası.
- Güncel (Ekim 2026): federal kurumlar Humane Borders'ın bir düzine su istasyonunun izinlerini yenilemedi (kurumlar çöp ve "çekim etkisi" gerekçesi; kuruluş istasyonların temiz tutulduğunu söylüyor) — tarafsız aktarılacak.


---
# Ek yöntemler (Aralık 2026) — src/17, 18, 19

## K-037 · Merkezi limit teoremi (src/17)
- 300 aydan iadeli 10.000 örneklem. Ortalamanın çarpıklığı: n = 1 → 2,01; n = 5 → 0,87; n = 30 → 0,34; n = 100 → 0,13. Standart hata n = 30'da 1,14 (kuram 1,13).
- Neden: ham verinin normal olmamasıyla ortalamaların normale yaklaşması farklı şeyler.
- Sınır: teorem bağımsız gözlem ister, aylarımız ardışık ilişkili (K-038).

## K-038 · Rastgelelik testi ve kendi bulgumuzu çürütme (src/17)
- Runs testi: ham taze ölüm z = −8,2 (p < 0,001); mevsim medyanı çıkarılmış z = −4,1 (p < 0,001); NB kalıntısı z = −0,8 (p = 0,42).
- Ljung-Box (12 ay) NB kalıntısında da p < 0,001: küçük bir gecikmeli ilişki kalıyor (r₁ = 0,18). Klasik standart hatalar iyimser olabilir.
- Çözüm: Newey-West (HAC, 12 ay). Esneklik 0,51 sağlam (%95 GA 0,37–0,64; β = 1 hipotezi z = −7,2 ile red). Taze ölümde trend yok (p = 0,97). Title 42 etkisiz (p = 0,42).
- DEĞİŞEN SONUÇ: tüm ölümlerdeki +%2/yıl trendi p = 0,001 → 0,055. Bulgu listesinden çıkarıldı. Tüm ölüm esnekliği de anlamsızlaştı (p = 0,049 → 0,078).

## K-039 · Doğrusal regresyon neden ana model değil? (src/17)
- Aynı girdiler, aynı eğitim/test. OLS: R² = 0,46, 40 ayda negatif ölüm tahmini (en düşük −3,2), Breusch-Pagan p < 0,001, kalıntı Shapiro p < 0,001, test MAE 3,21. NB: negatif tahmin 0, test MAE 2,98. Mevsim ortalaması 3,10 → OLS ondan da kötü.

## K-040 · Sınıflandırma: ölüm sıcaktan mı, başka nedenden mi? (src/18)
- Örneklem: nedeni bilinen, konumu güvenilir 1.464 taze ölüm. Eski kalıntı alınmadı (bulunma ayı ölüm ayı değil); "belirtilmemiş maruziyet" alınmadı (etiketi belirsiz).
- Bölme: rastgele değil zamana göre (FY2000–19 / FY2020–24). Ayar seçimi yalnızca eğitimde, 5 katlı CV; aynı toplu olay aynı katta (sızıntı önlemi).
- Ölçüt: dengeli doğruluk (testte sıcak %77,4; düz doğruluk "hep sıcak" diyeni ödüllendirir).
- Test dengeli doğruluk / AUC: Naive Bayes %73,8 / 0,82 · KNN %73,0 / 0,81 · Lojistik %72,6 / 0,85 · SVM %71,4 / 0,80 · **Mayıs–Eylül kuralı %77,8 / 0,78**. Kural da yalnızca eğitim yıllarından çıkarıldı.
- Kurala göre fark (bootstrap %95 GA): Lojistik −5,2 puan (−10,2; −0,1), SVM −6,5 (−12,2; −0,9) → anlamlı geride; Naive Bayes −4,0 (−9,9; +1,9), KNN −4,8 (−10,4; +0,8) → fark kesin değil.
- Sık sorulan soru: "Model kötü mü?" Rastgeleden iyi, ama sinyalin çoğu mevsimde. Karmaşık model her zaman daha iyi değildir. Yalnızca lojistiğin AUC'si daha yüksek: riski sıralamada faydalı.
- Dikkat: enlem ile sınıra uzaklık birbirine bağlı → lojistik katsayılar tek tek yorumlanmaz.

## K-041 · Kümeleme ve doğrulaması (src/19)
- K-Means, k = 2–12, km cinsinden konum. Silhouette en yüksek k = 5 (0,465). Davies-Bouldin de k = 5'te en iyi (0,694).
- Doğrulama: (1) aynı alandaki rastgele noktalarda silhouette 0,38 → yapı var ama orta güçte; (2) %80 alt örneklemle kararlılık ARI 0,99; (3) Humane Borders koridorlarıyla uyum ARI 0,48.
- Batı kümesi (n = 940): iskelet %50, taze %20 → en geç bulunan bölge.
- DBSCAN: eps 5 km / min 20 → 19 küme, %45 gürültü; eps 8 km / min 20 → noktaların %80'i tek kümede. Ayrık yoğun adalar yok; K-034’teki "nokta değil koridor" sonucunu destekler.

## K-042 · Benzerlik ölçüsü ve mesafe düzeltmesi (src/19)
- Koridorların 12 aylık taze ölüm profili kosinüsle karşılaştırıldı (≥ 30 taze ölümü olan 9 koridor). En benzer San Miguel–Cowlick 0,97; en farklı Douglas–Cabeza Prieta 0,66. Öklid değil kosinüs: koridor büyüklüğü (601'e 32) sonucu belirlemesin.
- Sunum düzeltmesi: sınıra ve yerleşime mesafe Haversine değil, düzleme çevrilmiş koordinatlarda Öklid'dir. Haversine yalnızca toplu ölüm kümelerinde (src/09) kullanılıyor.

## K-043 · Dış etkenler yalnızca bağlam olarak anlatılır (src/21)
- Göç eğilimleri, rota değişimi, denetim ve Title 42 literatürden aktarıldı. Zamanlama uyuyor, ama verimiz hiçbirinin payını ayrı ölçmüyor.

## K-044 · Kişi düzeyindeki veri depoya konmaz
- Humane Borders verinin değiştirilmemesini istiyor; değiştirilmemiş hâli ise isim içeriyor. İkisini birden sağlayan tek yol, veriyi koymamak ve kaynağa yönlendirmek.

## K-045 · Eksik yaş: silme ve doldurma denendi (src/22)
- Ortalama, medyan, koridor medyanı ve KNN: hata 8,3–8,5 yıl, yayılım kaybı %18–20. Silme: 1.504 kayıt, %94'ü eski kalıntı (yaşı bilinenlerde %42).
- Karar: K-021 geçerli, yaş "bilinmiyor" kalır.

## K-046 · Ölçekleme deneyi genişletildi (src/22)
- Ondalık ölçekleme ve vektör normu eklendi; ikisi de değişkenleri ortak merkeze getirmiyor. Yapay veride Robust dört durumun üçünde en dayanıklı; çift tepeli veride Z-score daha iyi (0,04'e karşı 0,42).

## K-047 · Mantık kuralları (src/22)
- Kışın "sıcak" görünen 8 taze ölümün çoğunda neden susuzluk. Sıcak grubundaki 1.353 kaydın 2'sinde soğuk da geçiyor; sonucu değiştirmediği için bırakıldı.

## K-048 · Ana bulgu 17 farklı kurulumda sınandı (src/17)
- Değiştirilenler: model (Poisson, 12 ay kuklası, yıl ve Title 42 olmadan, önceki ayın geçişi, iki ayın ortalaması), veri (toplu ölümler, uç aylar, Title 42 dönemi, ilk iki yıl çıkarıldı; yalnızca 2000–2010, 2011–2024, Pima), tanım (1 gün, 3 hafta, 5 hafta; yalnızca sıcak, sıcak dışı).
- Ana modelle birlikte 18 sonucun 18'inde %95 güven aralığının tamamı 1'in altında. Nokta tahminleri 0,32–0,55.
- Zayıf nokta: yalnızca 2000–2010'da aralık sıfırı içeriyor (−0,06 ile 0,71). Sunumda açıkça söylenir.

## K-049 · Orantılı olsaydı hesabı (src/14)
- 2000–04 oranı sürseydi 2015–19'da 48 taze ölüm beklenirdi. Esneklik 0,51 ile 135; gerçekleşen 134. Sonucu tek bakışta anlatan sağlama olarak kullanıldı.

## K-050 · Öneri takvimi: 3 koridor × 3 ay (src/15)
- 2015–24'te en çok taze ölüm görülen üç koridor ile haziran–ağustos: 132 kutunun 9'u, 475 taze ölümün 175'i (%36,8).
- Seçim aynı veriyle yapıldığı için sonucu şişirebilirdi. Seçimde kullanılmayan 2000–14 ile sınandı: 1.129 taze ölümün 427'si (%37,8). Desen geçici değil.
