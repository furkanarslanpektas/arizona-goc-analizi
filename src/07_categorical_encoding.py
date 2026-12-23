"""Adım 7 — Kategorik veri: envanter → gruplama (genelleme) → yaş binning → encoding.
İlke: Kategorik veri doğrudan normalize edilemez; önce encoding. Her yöntem her kategorik veriye uygulanamaz.
Kural: NOMİNAL (sırasız) → one-hot · ORDİNAL (sıralı) → sırayı koruyan tamsayı · İKİLİ → 0/1
Nadir kategori kuralı (önceden): < 30 kayıt (≈ %0,7) olan seviye 'Diğer' altında toplanır."""
import pandas as pd, numpy as np, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"
d = pd.read_csv(P / "deaths_clean.csv")
RARE = 30

# ---------- 1) Envanter ----------
inv = []
for col, kind in [("Sex", "nominal"), ("Corridor", "nominal"), ("County", "nominal"),
                  ("Surface Management", "nominal"), ("Cause of Death", "nominal"),
                  ("Location Precision", "ordinal"), ("Body Condition", "ordinal"), ("identified", "ikili")]:
    vc = d[col].value_counts(dropna=False)
    inv.append({"değişken": col, "tür": kind, "seviye": d[col].nunique(), "eksik": int(d[col].isna().sum()),
                f"nadir(<{RARE})": int((vc < RARE).sum()), "en_sık": f"{vc.index[0]} ({vc.iloc[0]})"})
inv = pd.DataFrame(inv); print(inv.to_string(index=False), "\n")

# ---------- 2) Gruplama (genelleme — 'istisnalar kaideyi bozmaz') ----------
# K-017 Ölüm nedeni: tıbbi açıdan anlamlı 6 grup. 'Skeletal Remains' bir NEDEN değil, nedenin
#        belirlenemediğini söyler → 'Belirlenemedi' grubuna. Exposure, adli tıp metninden SICAK/SOĞUK'a ayrılır.
ome = d["OME Determined COD"].fillna("").str.upper()
def cause_group(c, txt):
    if c == "Exposure":
        if "HYPOTHERMIA" in txt: return "Maruziyet – soğuk"
        if any(k in txt for k in ["HYPERTHERMIA", "HEAT", "DEHYDRATION"]): return "Maruziyet – sıcak"
        return "Maruziyet – belirtilmemiş"
    if c in ("Skeletal Remains", "Undetermined", "Pending") or pd.isna(c): return "Belirlenemedi"
    if c == "Drowning": return "Boğulma"
    if c in ("Blunt Force Injury", "Gunshot Wound", "Other Injury / Homicide", "Other Injury",
             "Motor Vehicle Accident", "Asphyxia", "Exsanguination", "Lightning Strike"): return "Travma / şiddet / kaza"
    return "Hastalık / tıbbi"            # kalp, diğer hastalık, diyabet, gebelik, cenin, madde
d["cause_group"] = [cause_group(c, t) for c, t in zip(d["Cause of Death"], ome)]

# K-018 Arazi yönetimi: 23 seviye → 6 anlamlı arazi türü
land = {"Tohono Oodham Nation": "Kabile arazisi", "Tohono Oodham Nation, San Xavier": "Kabile arazisi",
        "Gila River Indian Community": "Kabile arazisi", "Cocopah Indian Reservation": "Kabile arazisi",
        "Cabeza Prieta National Wildlife Refuge": "Federal koruma alanı", "Organ Pipe Cactus National Monument": "Federal koruma alanı",
        "Ironwood Forest National Monument": "Federal koruma alanı", "Sonoran Desert National Monument": "Federal koruma alanı",
        "Buenos Aires National Wildlife Refuge": "Federal koruma alanı", "Coronado National Memorial": "Federal koruma alanı",
        "Barry M. Goldwater Air Force Range": "Askeri alan", "Fort Huachuca": "Askeri alan",
        "Bureau of Land Management": "Federal çok amaçlı", "US Forest Service": "Federal çok amaçlı",
        "Bureau of Reclamation": "Federal çok amaçlı", "International Boundary and Water Commission": "Federal çok amaçlı",
        "State of Arizona": "Eyalet / yerel", "Pima County": "Eyalet / yerel", "City of Tucson": "Eyalet / yerel",
        "State or Local Park": "Eyalet / yerel", "Private": "Özel arazi",
        "Pima County Office of the Medical Examiner": "Bilinmiyor / taşınmış",
        "Maricopa County Office of the Medical Examiner": "Bilinmiyor / taşınmış"}
d["land_type"] = d["Surface Management"].map(land)
assert d["land_type"].notna().all(), "eşlenmeyen arazi türü var"

# K-019 Koridor: nadir koridorlar (<30) 'Diğer'
vc = d["Corridor"].value_counts()
d["corridor_g"] = d["Corridor"].where(d["Corridor"].map(vc) >= RARE, "Diğer")

# Cinsiyet: 3 eksik → 'undetermined' (kayıt zaten belirlenemeyen kategori içeriyor)
d["sex"] = d["Sex"].fillna("undetermined")

# ---------- 3) Ordinal değişkenler: sırayı koruyan kod ----------
# K-020 Konum hassasiyeti: küçük sayı = daha hassas. 'taşınmış' ve 'tarif yok' sıralanamaz → NaN + bayrak
prec = {"GPS Coordinate (precise to within ca. 300ft./100m)": 1,
        "Street Address (precise to within ca. 1000ft/300m)": 2,
        "physical description with directions, distances, and landmarks (precise to within 1mi/2km)": 3,
        "vague physical description (precise to within 10mi/15km)": 4}
d["precision_rank"] = d["Location Precision"].map(prec)
d["location_unreliable"] = d["precision_rank"].isna()

# ---------- 4) Yaş binning (sürekli → kategorik) + EKSİKLİK MEKANİZMASI ----------
# K-021 Yaş eksikliği rastgele DEĞİL: kimliksizlerde %98,6, kimliği belirlenenlerde %2,5 eksik.
#        → ortalama ile doldurmak yanlılık yaratır; 'Bilinmiyor' ayrı kategori olarak tutulur.
miss = d.groupby("identified")["Age"].apply(lambda s: s.isna().mean())
print("Yaş eksiklik oranı (kimlik durumuna göre):", miss.round(3).to_dict())
bins, labels = [-1, 17, 29, 44, 200], ["0–17 (çocuk)", "18–29 (genç)", "30–44 (orta)", "45+ (ileri)"]
d["age_group"] = pd.cut(d["Age"], bins=bins, labels=labels).cat.add_categories("Bilinmiyor").fillna("Bilinmiyor").astype(str)
d["age_group_rank"] = pd.cut(d["Age"], bins=bins, labels=False)      # ordinal kod; Bilinmiyor = NaN

# ---------- 5) Encoding ----------
d["identified_01"] = d["identified"].astype(int)                     # ikili
d["recent_death_01"] = d["recent_death"].astype(int)
nominal = ["sex", "cause_group", "land_type", "corridor_g"]
onehot = pd.get_dummies(d[nominal], prefix=["sex", "cause", "land", "corr"], dtype=int)   # tüm seviyeler (tanımlayıcı analiz)
# Regresyon için 'kukla değişken tuzağı' (dummy trap) → her gruptan bir referans seviye düşülür
# Referans = en sık seviye (alfabetik ilk değil): katsayılar 'en tipik duruma göre fark' olarak okunur
reg_src = d[nominal].apply(lambda c: pd.Categorical(c, categories=c.value_counts().index))
onehot_reg = pd.get_dummies(reg_src, prefix=["sex", "cause", "land", "corr"], dtype=int, drop_first=True)
enc = pd.concat([d[["record_id", "date", "fiscal_year", "ym", "Latitude", "Longitude", "Age", "pmi_rank",
                    "precision_rank", "age_group_rank", "identified_01", "recent_death_01", "location_unreliable",
                    "age_group"] + nominal], onehot], axis=1)
enc.to_csv(P / "deaths_encoded.csv", index=False)
onehot_reg.columns.to_series().to_csv(P / "regression_dummy_columns.csv", index=False)
print(f"\nOne-hot sütun sayısı: {onehot.shape[1]} (regresyon için {onehot_reg.shape[1]}, referans düşüldü)")
print("Referans seviyeler (en sık):", {c: d[c].value_counts().index[0] for c in nominal})

# ---------- 6) YANLIŞ yöntemin gösterimi: nominal veriye label encoding ----------
codes = d["corridor_g"].astype("category").cat.codes
cat_map = dict(enumerate(d["corridor_g"].astype("category").cat.categories))
print("\nLabel encoding (YANLIŞ) koridor kodları:", cat_map)
print(f"'Ortalama koridor' = {codes.mean():.2f} → '{cat_map[round(codes.mean())]}'?? Anlamsız: koridorlar arasında sıra yok.")

# Özet tablolar (karar günlüğü ve grafik için)
summary = {c: d[c].value_counts().to_dict() for c in ["cause_group", "land_type", "corridor_g", "age_group", "sex"]}
json.dump(summary, open(P / "categorical_summary.json", "w"), ensure_ascii=False, indent=1)
for c in ["cause_group", "land_type", "age_group"]:
    print(f"\n{c}:\n", d[c].value_counts().to_string())
d[["record_id", "cause_group", "land_type", "corridor_g", "age_group", "sex"]].to_csv(P / "deaths_categories.csv", index=False)
