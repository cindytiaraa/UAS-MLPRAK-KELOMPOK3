# KETENTUAN PENGERJAAN — UAS-MLPRAK-Kelompok3

> **Untuk siapa file ini?** Untuk Alisya, Nadine, Lead/Saya — dan untuk AI Agent
> yang membantu kami di sesi berikutnya (*system context*).
> Aturan di sini WAJIB diikuti agar kode dari 3 orang bisa digabung tanpa *refactoring* ulang
> dan tanpa *merge conflict*.

---

## 1. Konteks Proyek

| Hal | Keterangan |
|---|---|
| Dataset | `PRSA_data_2010.1.1-2014.12.31.csv` (Beijing, per jam, 2010–2014, 43.824 baris) |
| Target | `pm2.5` (setelah *cleaning* dinamai ulang menjadi `pm25`, lihat §5) |
| Kolom lain | `No`, `year`, `month`, `day`, `hour`, `DEWP`, `TEMP`, `PRES`, `cbwd` (NW/NE/SE/cv), `Iws`, `Is`, `Ir` |
| Bahasa/library | Python: `pandas`, `numpy`, `scikit-learn`, `matplotlib`/`seaborn` |
| Prinsip | **KISS** (*Keep It Simple*). Dilarang *over-engineering*/OOP berlebihan. Alur harus terbaca orang lain dalam 5 menit. |

Alur data (kontrak antar-anggota, jangan diubah sepihak):

```
data/raw/PRSA_data_2010.1.1-2014.12.31.csv
    │  [RAW — tidak pernah diubah isinya]
    ▼
Alisya  → data/processed/pm25_clean.csv     (dataset bersih, siap pakai)
    ▼
Nadine  → fitur + train/test split berbasis waktu + model baseline
    ▼
Lead    → perbandingan model, tuning, evaluasi (RMSE/MAE/R²), integrasi akhir
```

---

## 2. Aturan Git & Branching (Anti-Konflik)

### 2.1 Alur branch

```
main ──► dev ──► feature/<nama>-<tugas>
 (final)  (gabungan   (kerja masing-masing orang)
           tahap)
```

| Branch | Isi | Boleh push langsung? |
|---|---|---|
| `main` | Hasil akhir yang sudah dicek Lead, siap dinilai | **TIDAK.** Hanya Lead yang merge ke sini |
| `dev` | Gabungan pekerjaan yang sudah selesai per tahap | **TIDAK.** Merge hanya lewat Pull Request dari branch `feature/...` |
| `feature/alisya-eda-preprocessing` | Punya Alisya | Ya, oleh Alisya |
| `feature/nadine-baseline-modeling` | Punya Nadine | Ya, oleh Nadine |
| `feature/lead-advanced-modeling` | Punya Lead | Ya, oleh Lead |

Format nama branch wajib: `feature/<nama>-<tugas-singkat>` (huruf kecil, pakai `-`, tanpa spasi).

### 2.2 Aturan main

1. **Satu orang, satu branch, satu file utama.** Alisya hanya mengedit
   `notebooks/01_*.ipynb` + `src/preprocessing.py`; Nadine hanya `02_*.ipynb` +
   `src/feature_engineering.py`; Lead hanya `03_*.ipynb` + `src/modeling.py`.
   Dilarang mengedit file milik orang lain — kalau perlu, bahas dulu di grup.
2. **Sebelum mulai kerja, tarik perubahan terbaru:** `git pull origin dev`.
3. **Commit kecil & jelas**, pesan Bahasa Indonesia/Inggris konsisten, contoh:
   `Add: EDA distribusi pm2.5 dan missing value`, `Fix: imputasi NA pm25`.
   Awali dengan kata kerja: `Add`/`Fix`/`Update`/`Refactor`.
4. **Push hanya ke branch sendiri**, tidak pernah ke `main`/`dev`.
5. **Selesai satu tugas → buka Pull Request** `feature/<nama>-<tugas>` → `dev`,
   minta anggota lain mengecek (*review*) sebelum merge.
6. **Jangan pernah** `git push --force`, meng-*reset* branch orang, atau menghapus
   branch orang lain.
7. Setiap anggota membuat venv sendiri (`.venv/`, tidak di-commit) lalu
   `pip install -r requirements.txt`.

### 2.3 Perintah awal (sekali per orang)

```bash
git clone <url-repo-github>
cd UAS-MLPRAK-Kelompok3
# buat branch kerja masing-masing dari dev
git checkout dev
git checkout -b feature/alisya-eda-preprocessing   # Alisya
# git checkout -b feature/nadine-baseline-modeling  # Nadine
# git checkout -b feature/lead-advanced-modeling    # Lead
```

> Catatan path: gunakan **path relatif dari root repo** (mis. `data/raw/...`),
> jangan pernah menulis path absolut komputer sendiri (`/home/siapa/...`) di kode.

---

## 3. Standar Kejelasan Metode (WAJIB — untuk manusia & AI Agent)

Setiap kode *preprocessing*, *feature engineering*, atau *modeling* **wajib** disertai
penjelasan berisi:

- **(a) Apa yang dilakukan** — secara konkret (kolom apa, diubah jadi apa).
- **(b) Mengapa metode ini dipilih dibanding alternatif lain** — termasuk kelemahannya.
- **(c) Hasil pengecekan** — angka/output bukti (mis. "NA berkurang dari X menjadi 0").

Tulis sebagai **cell Markdown di notebook** dan/atau **komentar di `src/`**.
AI Agent yang membantu proyek ini wajib mengikuti standar yang sama.

### Template (salin ke notebook/src)

```markdown
### [Nama Langkah] — [kolom/metode]
- **Apa:** ...
- **Mengapa metode ini (vs alternatif ...):** ...
- **Hasil pengecekan:** jumlah NA / bentuk data / perubahan distribusi sebelum-sesudah.
```

### Contoh yang diharapkan (isi final oleh pemilik tugas, bukan asal salin)

```markdown
### Imputasi missing value `pm2.5`
- **Apa:** Nilai `NA` pada `pm2.5` diisi ...
- **Mengapa metode ini (vs alternatif hapus baris / median global):**
  data bersifat deret waktu per jam, sehingga tetangga waktunya (jam sebelum/sesudah)
  lebih relevan daripada median global. Hapus baris berisiko menghilangkan pola waktu
  dan mengurangi data berurutan; median global mengabaikan tren jam-an.
- **Hasil pengecekan:** NA pada `pm25` menjadi 0 dari semula ...
```

```markdown
### Pembagian train-test
- **Apa:** data diurutkan waktu, 80% awal = train, 20% akhir = test (mis. test = 2014).
- **Mengapa metode ini (vs random split):** random split membocorkan masa depan ke masa
  latihan (*data leakage*) dan membuat skor terlihat terlalu bagus untuk time-series.
```

---

## 4. Pembagian Tugas (Modular & Paralel)

### Alisya — EDA & Data Cleaning/Preprocessing

- **File miliknya:** `notebooks/01_alisya_eda_preprocessing.ipynb`, `src/preprocessing.py`
- **Tugas:**
  - EDA: distribusi tiap kolom, korelasi awal, pola PM2.5 per waktu.
  - Hitung missing value semua kolom; tangani `NA` pada `pm2.5` (target) dan kolom lain dengan alasan tertulis (§3).
  - Encoding `cbwd` (NW/NE/SE/cv) — pilih metode (one-hot/label) dengan alasan tertulis.
  - Cek outlier & tipe data (`NA` terbaca sebagai string, dsb.); rapikan nama kolom.
  - Gabung `year/month/day/hour` menjadi kolom waktu bila perlu.
- **Deliverable:** `data/processed/pm25_clean.csv` + notebook 01 yang sudah *run all*.
- **Selesai bila:** Nadine & Lead bisa langsung memakai CSV itu tanpa cleaning tambahan.

### Nadine — Feature Engineering & Baseline Modeling

- **File miliknya:** `notebooks/02_nadine_feature_engineering_baseline.ipynb`, `src/feature_engineering.py`
- **Tugas:**
  - Fitur waktu (jam/bulan, siklis bila dipilih) dan/atau fitur *lag* PM2.5 — hanya bila beralasan (§3).
  - Pembagian train–test yang valid untuk time-series (**time-based split**, bukan random).
  - Satu model *baseline* sederhana (mis. Linear Regression) + metrik awal RMSE/MAE/R².
  - Pastikan fitur *lag* dibuat **setelah** split / tanpa membocorkan masa depan (*look-ahead leakage*).
- **Deliverable:** notebook 02 yang sudah *run all*, tabel metrik baseline.
- **Input:** `pm25_clean.csv` dari Alisya. **Jangan** mengubah file itu.

### Lead/Saya — Advanced Modeling, Evaluation & Integrasi Akhir

- **File miliknya:** `notebooks/03_lead_modeling_evaluation.ipynb`, `src/modeling.py`, `README.md`
- **Tugas:**
  - Bandingkan beberapa algoritma (mis. Random Forest, Gradient Boosting/XGBoost bila tersedia, SVR) dengan split yang sama dari Nadine.
  - Tuning sederhana (mis. `RandomizedSearchCV` kecil / `GridSearchCV`) + evaluasi RMSE, MAE, R².
  - Tabel perbandingan model; pilih model terbaik dengan alasan tertulis (§3).
  - Integrasi akhir: rapikan README, cek semua notebook bisa dijalankan berurutan dari nol, merge ke `main`.
- **Deliverable:** notebook 03 *run all*, tabel perbandingan model, repo siap dinilai.

---

## 5. Konvensi Penamaan File & Variabel

Supaya kode 3 orang langsung nyambung tanpa refactoring:

### File

| Jenis | Pola | Contoh |
|---|---|---|
| Notebook | `0<n>_<nama>_<tugas>.ipynb` | `01_alisya_eda_preprocessing.ipynb` |
| Script | nama peran, `snake_case.py` | `src/preprocessing.py` |
| Data bersih | `pm25_clean.csv` (nama tetap!) | `data/processed/pm25_clean.csv` |
| Gambar | `outputs/figures/<isi>.png` | `outputs/figures/distribusi_pm25.png` |

### Variabel & kolom

- Semua variabel Python: **`snake_case`** (`df_clean`, `X_train`, `y_test`, `hasil_model`).
- Nama variabel tahap data (jangan tertukar):
  `df_raw` (mentah) → `df_clean` (Alisya) → `df_feature` (Nadine, setelah fitur & split).
- Kolom target: di **raw** bernama `pm2.5`; sejak *preprocessing* Alisya **wajib** diubah menjadi
  `pm25` (titik membuat nama hampir tak bisa dipakai sebagai variabel/atribut). Semua anggota
  memakai `pm25` setelah tahap itu.
- Kolom waktu: `year, month, day, hour` dipertahankan apa adanya di `pm25_clean.csv`
  (kolom waktu tambahan hanya ditambah Nadine di tahap fitur).
- Nilai acak: selalu `random_state=42`.
- Impor & urutan sel notebook: impor di sel awal; jangan menyebar impor acak di tengah.
- Satu notebook = satu alur utuh; sebelum PR wajib **Restart & Run All** tanpa error.

### Yang DILARANG di-commit

Sudah diatur di `.gitignore`: `__pycache__/`, `.venv/`, `.ipynb_checkpoints/`,
`*.zip`, model `*.pkl/*.joblib`, gambar/output sementara, path absolut lokal,
dan file CSV besar selain dataset resmi soal.

---

## 6. Checklist Sebelum Buka Pull Request

- [ ] Branch sendiri (`feature/<nama>-<tugas>`), bukan `main`/`dev`.
- [ ] Hanya file milik sendiri yang berubah.
- [ ] Setiap langkah ada penjelasan (a) apa, (b) mengapa vs alternatif, (c) hasil cek (§3).
- [ ] Notebook sudah *Restart & Run All*, nol error, nol sel kosong yang tertinggal.
- [ ] `git status` bersih dari file sampah (venv, checkpoint, `.pkl`).
- [ ] Sudah `git pull origin dev` terbaru sebelum push terakhir.
