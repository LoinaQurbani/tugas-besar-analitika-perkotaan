# Data Analisis Tipologi Kapanewon Sleman

- `raw_data/` memuat dua tabel Query Builder untuk analisis 2021 serta berkas sumber tahun lain yang disimpan sebagai referensi.
- `spatial_data/` memuat batas kapanewon (HDX–BPS) dan batas kabupaten (GADM).
- `clean_data/` memuat dataset 17 kapanewon, keanggotaan klaster, ringkasan profil, dan delapan grafik yang dihasilkan notebook.
- `scripts/jalankan_analisis.py` menjalankan notebook untuk menghasilkan ulang tabel dan grafik.

## Menjalankan ulang

Buka `../notebook/uas-RA-01-notebook.ipynb` dengan Jupyter dan jalankan semua sel dari kernel Python 3. Gunakan lingkungan Python dengan paket ipykernel, numpy, pandas, matplotlib, seaborn, scipy, scikit-learn, openpyxl, dan shapely.

Untuk menjalankan dari terminal, pasang juga nbformat dan nbclient, lalu jalankan `python data/scripts/jalankan_analisis.py` dari folder utama paket. Untuk membaca hasil tanpa menjalankan Python, buka `../notebook/uas-RA-01-notebook.html` di peramban.
