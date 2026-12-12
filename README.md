# UAS-MLPRAK-Kelompok3 — Prediksi Kualitas Udara Beijing (PM2.5)

Proyek UAS Praktikum Machine Learning. Dataset: `PRSA_data_2010.1.1-2014.12.31.csv`
(data PM2.5 Beijing per jam, 2010–2014, 43.824 baris).

**Anggota:**
- Alisya — EDA & Preprocessing
- Nadine — Feature Engineering & Baseline Modeling
- Lead/Coordinator (Saya) — Advanced Modeling, Evaluation & Integrasi Akhir

> **WAJIB BACA SEBELUM NGODING:** [`docs/KETENTUAN_PENGERJAAN.md`](docs/KETENTUAN_PENGERJAAN.md)
> — berisi aturan Git/branching, standar penulisan metode, konvensi nama, dan pembagian tugas.

## Struktur Folder

```
UAS-MLPRAK-Kelompok3/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/PRSA_data_2010.1.1-2014.12.31.csv   # dataset asli, jangan diubah
│   └── processed/pm25_clean.csv                # output FINAL Alisya (setelah selesai)
├── docs/KETENTUAN_PENGERJAAN.md                # aturan tim, baca dulu!
├── notebooks/
│   ├── 01_alisya_eda_preprocessing.ipynb
│   ├── 02_nadine_feature_engineering_baseline.ipynb
│   └── 03_lead_modeling_evaluation.ipynb
├── src/
│   ├── preprocessing.py        # milik Alisya
│   ├── feature_engineering.py  # milik Nadine
│   └── modeling.py             # milik Lead
└── outputs/
    ├── figures/                # grafik yang disimpan (selain di notebook)
    └── models/                 # model terlatih (umumnya tidak di-commit)
```

## Cara Menjalankan (berurutan)

```bash
git clone <url-repo-github>
cd UAS-MLPRAK-Kelompok3
python -m venv .venv
# aktifkan venv: Linux/Mac -> source .venv/bin/activate | Windows -> .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/01_alisya_eda_preprocessing.ipynb
```

Alur data:

```
data/raw/*.csv
  -> [Alisya]  data/processed/pm25_clean.csv
  -> [Nadine]  fitur waktu/lag + split train-test berbasis waktu + baseline
  -> [Lead]    bandingkan model lain, tuning, evaluasi RMSE/MAE/R², integrasi akhir
```

## Status

- [ ] 01 — EDA & preprocessing (Alisya)
- [ ] 02 — Feature engineering & baseline (Nadine)
- [ ] 03 — Advanced modeling & evaluasi (Lead)
