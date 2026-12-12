"""Advanced Modeling & Evaluation — Pemilik: Lead/Saya (Coordinator).

Input : hasil feature engineering + split milik Nadine (notebook 02)
Output: perbandingan model, tuning, metrik RMSE/MAE/R2, model terbaik

Standar metode (lihat docs/KETENTUAN_PENGERJAAN.md §3):
Setiap langkah WAJIB punya komentar berisi (a) apa yang dilakukan,
(b) mengapa metode ini vs alternatif lain, (c) hasil pengecekan.

TODO Lead:
- [ ] Samakan split dengan Nadine (jangan ubah diam-diam).
- [ ] Bandingkan beberapa algoritma dengan metrik yang sama (RMSE/MAE/R2).
- [ ] Tuning sederhana, pilih model terbaik dengan alasan tertulis.
- [ ] Integrasi akhir: README, cek notebook 01->02->03 bisa run dari nol.
"""

# TODO Lead: impor library yang dibutuhkan di sini / di notebook 03.
RANDOM_STATE = 42
