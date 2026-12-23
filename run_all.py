"""Projeyi ham veriden baştan üretir — Windows, Mac ve Linux'ta çalışır.
Kullanım (proje klasöründe):  python run_all.py
Süre: yaklaşık 1–2 dakika. Çıktılar: data/processed/ (tablolar) ve figures/ (şekiller)."""
import subprocess, sys, os, importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

# 1) Kütüphane kontrolü
need = {"pandas": "pandas", "numpy": "numpy", "scipy": "scipy", "matplotlib": "matplotlib",
        "sklearn": "scikit-learn", "statsmodels": "statsmodels", "pdfplumber": "pdfplumber"}
missing = [pip for mod, pip in need.items() if importlib.util.find_spec(mod) is None]
if missing:
    print("Eksik kütüphane var. Şu komutu çalıştırıp tekrar dene:\n")
    print(f"    {Path(sys.executable).name} -m pip install {' '.join(missing)}\n")
    sys.exit(1)

# 2) Adımlar (sırası önemli: her adım bir öncekinin çıktısını kullanır)
STEPS = [
    ("PDF'ten Tucson aylık yakalamaları", ["src/01_extract_cbp_pdf.py", "data/raw/cbp_monthly_fy2000_fy2020.pdf",
                                          "data/processed/tucson_monthly_fy2000_fy2020.csv"]),
    ("Temizlik ve birleştirme", ["src/02_clean_and_merge.py"]),
    ("Duyarlılık testi", ["src/03_sensitivity_test.py"]),
    ("Principal moments ve normallik", ["src/04_principal_moments.py"]),
    ("Dağılım grafikleri (Şekil 1–4)", ["src/05_distribution_plots.py"]),
    ("Normalizasyon deneyi (Şekil 5–6)", ["src/06_normalization_experiment.py"]),
    ("Kategorik veri ve encoding", ["src/07_categorical_encoding.py"]),
    ("Kategorik grafikler (Şekil 7–8)", ["src/08_categorical_plots.py"]),
    ("Outlier analizi", ["src/09_outlier_analysis.py"]),
    ("Outlier etki testi (Şekil 9)", ["src/10_outlier_impact.py"]),
    ("Feature engineering", ["src/11_feature_engineering.py"]),
    ("VIF ve PCA (Şekil 10)", ["src/12_pca_feature_selection.py"]),
    ("Sebep–sonuç grafikleri (Şekil 11–14)", ["src/13_causal_eda_plots.py"]),
    ("Hipotez testleri ve NB regresyon", ["src/14_hypothesis_tests_regression.py"]),
    ("Sıcak nokta ve tahmin modeli (Şekil 15–16)", ["src/15_hotspot_forecast.py"]),
    ("Sunum grafikleri (figures/slides, G01–G10)", ["src/16_slide_figures.py"]),
    ("Merkezi limit, rastgelelik, doğrusal regresyon (Şekil 17–18)", ["src/17_linear_clt_randomness.py"]),
    ("Sınıflandırma: lojistik, Naive Bayes, KNN, SVM (Şekil 19)", ["src/18_classification.py"]),
    ("Kümeleme ve benzerlik (Şekil 20–21)", ["src/19_clustering.py"]),
    ("Sunum için ek grafikler (G16–G18)", ["src/20_slide_figures_ek.py"]),
    ("Kavram ve bağlam grafikleri (G06, G07, G16, G19–G21)", ["src/21_context_figures.py"]),
    ("Eksik değer ve ölçekleme deneyleri (Şekil 22)", ["src/22_missing_scaling_experiments.py"]),
]

(ROOT / "data/processed").mkdir(parents=True, exist_ok=True)
(ROOT / "figures").mkdir(exist_ok=True)
env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", MPLBACKEND="Agg", PYTHONWARNINGS="ignore")
log = open(ROOT / "run_log.txt", "w", encoding="utf-8")
for i, (name, args) in enumerate(STEPS, 1):
    print(f"[{i:2d}/{len(STEPS)}] {name} ...", end=" ", flush=True)
    r = subprocess.run([sys.executable] + args, env=env, capture_output=True, text=True, encoding="utf-8")
    log.write(f"\n===== {i}. {name} =====\n{r.stdout}\n{r.stderr}")
    if r.returncode != 0:
        print("HATA\n")
        print(r.stderr[-2000:])
        print("\nAyrıntı: run_log.txt")
        sys.exit(1)
    print("tamam")
log.close()
print(f"\nBitti. {len(list((ROOT / 'figures').glob('*.png')))} şekil figures/ klasöründe, "
      f"tablolar data/processed/ klasöründe. Her adımın çıktısı: run_log.txt")
