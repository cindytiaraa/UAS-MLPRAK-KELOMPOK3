"""Feature Engineering & Baseline — Pemilik: Nadine.

Input : data/processed/pm25_clean.csv   (hasil Alisya, JANGAN diubah)
Output: fitur + train/test split berbasis waktu + model baseline

Standar metode (lihat docs/KETENTUAN_PENGERJAAN.md §3):
Setiap langkah WAJIB punya komentar berisi (a) apa yang dilakukan,
(b) mengapa metode ini vs alternatif lain, (c) hasil pengecekan.

TODO Nadine:
- [ ] Fitur waktu / lag PM2.5 (hanya bila beralasan, hindari look-ahead leakage).
- [ ] Time-based split (mis. train 2010-2013, test 2014) — JANGAN random split.
- [ ] Model baseline sederhana + metrik RMSE/MAE/R2.
"""

import pandas as pd

CLEAN_PATH = "data/processed/pm25_clean.csv"
TARGET = "pm25"  # nama target SETELAH preprocessing Alisya (lihat KETENTUAN §5)


def load_clean(path: str = CLEAN_PATH) -> pd.DataFrame:
    """Muat dataset bersih dari Alisya."""
    df_clean = pd.read_csv(path)
    return df_clean


def split_time_based(df: pd.DataFrame, test_year: int = 2014):
    """TODO Nadine: split kronologis. Tulis alasan time-based split vs random split."""
    raise NotImplementedError


if __name__ == "__main__":
    df_clean = load_clean()
    print(df_clean.shape)
