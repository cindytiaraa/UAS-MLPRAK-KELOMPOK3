"""Preprocessing — Pemilik: Alisya.

Input : data/raw/PRSA_data_2010.1.1-2014.12.31.csv
Output: data/processed/pm25_clean.csv   (kontrak untuk Nadine & Lead)

Standar metode (lihat docs/KETENTUAN_PENGERJAAN.md §3):
Setiap langkah WAJIB punya komentar berisi (a) apa yang dilakukan,
(b) mengapa metode ini vs alternatif lain, (c) hasil pengecekan.

TODO Alisya:
- [ ] Muat CSV, ubah 'NA' menjadi NaN yang benar, cek tipe tiap kolom.
- [ ] Hitung & tangani missing value (terutama target `pm2.5` -> `pm25`).
- [ ] Encoding kolom kategorikal `cbwd` (NW/NE/SE/cv) + alasan pilihannya.
- [ ] Cek outlier, rapikan nama kolom, simpan ke data/processed/pm25_clean.csv.
"""

import pandas as pd

RAW_PATH = "data/raw/PRSA_data_2010.1.1-2014.12.31.csv"
CLEAN_PATH = "data/processed/pm25_clean.csv"


def load_data(path: str = RAW_PATH) -> pd.DataFrame:
    """Muat dataset mentah. TODO: sesuaikan penanganan 'NA'."""
    df_raw = pd.read_csv(path, na_values="NA")
    return df_raw


if __name__ == "__main__":
    df_raw = load_data()
    print(df_raw.shape)
    print(df_raw.dtypes)
    # TODO Alisya: cleaning di sini / di notebook 01, lalu simpan df_clean.
