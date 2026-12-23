# Ham veri

| Dosya | Depoda | Kaynak |
|---|---|---|
| `cbp_monthly_fy2000_fy2020.pdf` | Var | U.S. Customs and Border Protection, aylık sektör tabloları |
| `cbp_resp_tidytuesday.csv` | Var | CBP verisinin TidyTuesday kopyası (26.11.2024), mali yıl 2020–2024 |
| `ogis_migrant_deaths.csv` | **Yok** | Humane Borders ve Pima County Office of the Medical Examiner |

## Ölüm verisi neden yok?
Dosyada ölen kişilerin adları ve dosya numaraları var. Humane Borders ayrıca verinin değiştirilmeden, kaynak gösterilerek paylaşılmasını istiyor. İsimleri silip yüklemek bu koşula, isimlerle yüklemek gizliliğe aykırı olurdu.

## Nasıl eklenir?
1. [humaneborders.info](https://humaneborders.info) adresindeki haritayı açın ve bütün kayıtları CSV olarak indirin.
2. Dosyayı bu klasöre `ogis_migrant_deaths.csv` adıyla koyun.
3. Proje klasöründe `python run_all.py` çalıştırın.

Program ilk işlemde adları ve dosya numaralarını siler. Bu dosya `.gitignore` içindedir, yani `git add` onu yüklemez. **GitHub'ın web sayfasına sürükleyip bırakırken `.gitignore` çalışmaz; dosyayı elle dışarıda bırakın.**

Beklenen sütunlardan bazıları: `Name`, `ML Number`, `Reporting Date`, `Post Mortem Interval`, `Cause of Death`, `OME Determined COD`, `Latitude`, `Longitude`, `Corridor`, `Surface Management`, `Location Precision`.

Veri her ay güncelleniyor. Bizim kopyamız 4.527 kayıt içeriyordu; yeni indirilen dosyada sayılar biraz farklı çıkabilir.
