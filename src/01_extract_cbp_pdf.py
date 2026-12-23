"""CBP 'Monthly Encounters FY2000-FY2020' PDF'inden Tucson Sektörü aylık sayılarını çıkarır.
Her sayfa bir mali yıl (FY). Mali yıl Ekim'de başlar: FY2000 Ekim = takvim 1999-10.
Doğrulama: 12 ayın toplamı PDF'teki 'Yearly Total' ile eşit olmalı."""
import re, sys, pdfplumber, pandas as pd

pdf_path, out_path = sys.argv[1], sys.argv[2]
MONTHS = ["Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep"]
rows = []
with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        fy = int(re.search(r"FY (\d{4})", text).group(1))
        line = next(l for l in text.splitlines() if l.startswith("Tucson "))
        nums = [int(x.replace(",", "")) for x in line.split()[1:]]
        monthly, yearly = nums[:12], nums[12]
        assert sum(monthly) == yearly, f"FY{fy}: aylar toplamı {sum(monthly)} != yıllık {yearly}"
        for i, (m, v) in enumerate(zip(MONTHS, monthly)):
            cal_year = fy - 1 if i < 3 else fy          # Eki-Kas-Ara bir önceki takvim yılı
            cal_month = (i + 10 - 1) % 12 + 1
            rows.append({"fiscal_year": fy, "month_abbv": m.upper(),
                         "date": pd.Timestamp(cal_year, cal_month, 1),
                         "tucson_encounters": v,
                         "definition": "Title 8" if (fy < 2020 or (fy == 2020 and i < 5)) else "Title 8 + Title 42"})
df = pd.DataFrame(rows).sort_values("date")
df.to_csv(out_path, index=False)
print(df.groupby("fiscal_year")["tucson_encounters"].sum().to_string())
print("satır:", len(df), "| aralık:", df.date.min().date(), "→", df.date.max().date())
