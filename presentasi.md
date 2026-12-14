# Presentasi Tugas Besar Analitika Perkotaan
## Tipologi Kapanewon di Kabupaten Sleman Berdasarkan Klasterisasi Fasilitas Pendidikan dan Dinamika Kependudukan

---

# SLIDE 1 — COVER

```
╔══════════════════════════════════════════════════════════════════╗
║          ANALITIKA PERKOTAAN — TUGAS BESAR                      ║
║                                                                  ║
║   TIPOLOGI KAPANEWON DI KABUPATEN SLEMAN                        ║
║   Berdasarkan Klasterisasi Fasilitas Pendidikan                 ║
║   dan Dinamika Kependudukan (2020–2021)                         ║
║                                                                  ║
║   Kelompok : .....................                               ║
║   Program Studi : .....................                          ║
║   Tahun Ajaran : 2026/2027                                      ║
╚══════════════════════════════════════════════════════════════════╝
```

**Metode:** K-Means Clustering · Hierarchical Clustering · PCA · Visualisasi Spasial  
**Data:** BPS Kabupaten Sleman · Kemendikbud · Podes 2021

---

# SLIDE 2 — LATAR BELAKANG

## Mengapa Kabupaten Sleman?

Kabupaten Sleman adalah salah satu daerah dengan tekanan urban yang paling dinamis di Daerah Istimewa Yogyakarta. Beberapa fakta kunci:

| Indikator | Angka |
|---|---|
| Total Penduduk (2021) | **1.136.474 jiwa** |
| Luas Wilayah | **574,82 km²** |
| Jumlah Kapanewon | **17 kapanewon** |
| Jumlah Kalurahan | **86 kalurahan** |
| Total Unit TK/RA | **511 unit** |
| Total Unit SD/MI | **512 unit** |
| Total Unit SMP/MTs | **120 unit** |

### Tantangan Perencanaan

Kabupaten Sleman menghadapi **heterogenitas spasial yang tinggi** — mulai dari kawasan perkotaan padat di koridor selatan (berbatasan langsung dengan Kota Yogyakarta) hingga kawasan perdesaan di lereng Gunung Merapi di utara. Perbedaan ini menciptakan tantangan dalam:

1. **Distribusi fasilitas pendidikan** yang merata dan proporsional dengan kebutuhan
2. **Perencanaan berbasis tipologi** yang mengenali perbedaan karakteristik antar wilayah
3. **Proyeksi kebutuhan layanan** di kawasan yang bertumbuh cepat

### Relevansi Analitika Perkotaan

Pendekatan berbasis data (data-driven) memungkinkan identifikasi tipologi secara objektif, menggantikan kategorisasi administratif yang seringkali tidak mencerminkan realitas sosio-ekonomi di lapangan.

---

# SLIDE 3 — RUMUSAN MASALAH & TUJUAN

## Rumusan Masalah

> *Bagaimana pola distribusi fasilitas pendidikan dan dinamika kependudukan membentuk tipologi wilayah yang berbeda antar kapanewon di Kabupaten Sleman, dan apa implikasinya bagi perencanaan layanan perkotaan?*

### Pertanyaan Operasional:
1. Berapa jumlah klaster optimal yang merepresentasikan heterogenitas antar-kapanewon?
2. Apa karakteristik dominan masing-masing klaster?
3. Kapanewon mana yang memerlukan prioritas intervensi kebijakan?
4. Apakah terdapat pola spasial yang menunjukkan gradien urban-rural?

---

## Tujuan Penelitian

| No | Tujuan |
|---|---|
| 1 | Mengidentifikasi tipologi kapanewon di Kabupaten Sleman menggunakan pendekatan klasterisasi multivariat |
| 2 | Menganalisis profil masing-masing klaster berdasarkan 9 indikator fasilitas pendidikan dan kependudukan |
| 3 | Memetakan distribusi spasial tipologi kapanewon secara koropleth |
| 4 | Merumuskan rekomendasi kebijakan prioritas berdasarkan kuadran pertumbuhan vs. layanan |

---

# SLIDE 4 — KERANGKA METODOLOGI

## Alur Analisis

```
DATA MENTAH                   PRA-PEMROSESAN              ANALISIS
─────────────                 ──────────────              ────────
BPS Penduduk      ──┐
Kemendikbud       ──┤──► Feature Engineering ──► K-Means (K=3)
Podes 2021        ──┤    (9 indikator)           Hierarchical Ward
GeoJSON Sleman    ──┘    Z-Score Normalisasi      PCA Biplot

                                                     │
                                                     ▼
                                              VISUALISASI & INTERPRETASI
                                              • Peta Koropleth
                                              • Radar Chart
                                              • Kuadran Kebijakan
                                              • Rekomendasi
```

## Metode yang Digunakan

| Metode | Fungsi | Parameter |
|---|---|---|
| **K-Means Clustering** | Klasterisasi utama | K=3, random_state=42, n_init=10 |
| **Hierarchical Clustering** | Validasi & dendrogram | Linkage=Ward, metric=Euclidean |
| **Principal Component Analysis** | Reduksi dimensi & biplot | 2 komponen utama |
| **Silhouette Score** | Evaluasi kualitas klaster | Rentang: -1 s/d 1 |
| **Elbow Method** | Penentuan K optimal | Inertia vs. K |
| **Davies-Bouldin Index** | Evaluasi separasi klaster | Semakin kecil = semakin baik |

---

# SLIDE 5 — DATA & SUMBER

## Sumber Data

| Dataset | Sumber | Periode | Cakupan |
|---|---|---|---|
| Jumlah sekolah per kapanewon (TK/RA/SD/MI/SMP/MTs/SMA/MA/SMK) | Kemendikbud via BPS Sleman | 2020–2021 | 17 kapanewon |
| Desa berfasilitas PT (Perguruan Tinggi) | BPS Podes 2021 | 2021 | 86 kalurahan |
| Proyeksi penduduk per kapanewon per jenis kelamin | BPS Kabupaten Sleman | 2020–2027 | 17 kapanewon |
| Kepadatan penduduk (SP2020) | BPS — Sensus Penduduk 2020 | 2020 | 17 kapanewon |
| Batas wilayah kapanewon (GeoJSON) | HDX–BPS 2020, `JfrAziz/indonesia-district` | 2020 | 17 kapanewon |
| Batas luar Kabupaten Sleman | `mahendrayudha/indonesia-geojson` | — | 1 poligon kabupaten |

## Feature Engineering — 9 Indikator

```
INPUT (data mentah)             OUTPUT (fitur analisis)
────────────────────            ───────────────────────
Jumlah TK+RA        ──► tk_per10k       (unit per 10.000 jiwa)
Jumlah SD+MI        ──► sd_per10k       (unit per 10.000 jiwa)
Jumlah SMP+MTs      ──► smp_per10k      (unit per 10.000 jiwa)
Jumlah SMA+MA+SMK   ──► menengah_per10k (unit per 10.000 jiwa)
Total sekolah       ──► sekolah_per_km2 (unit per km²)
Jumlah penduduk     ──► kepadatan       (jiwa/km²)
Proyeksi 2020→2021  ──► pertumbuhan_pct (% per tahun)
Desa ada PT         ──► desa_PT         (jumlah kalurahan)
Jumlah madrasah     ──► porsi_madrasah  (% dari total sekolah)
```

> **Semua fitur dinormalisasi dengan Z-Score** sebelum dimasukkan ke algoritma klasterisasi untuk menghindari bias skala.

---

# SLIDE 6 — EVALUASI JUMLAH KLASTER

## Bagaimana Menentukan K Optimal?

Tiga metode digunakan secara bersamaan untuk konvergensi hasil:

![Evaluasi Jumlah Klaster](output/figures/02_evaluasi_jumlah_klaster.png)

### Hasil Evaluasi

| Metode | Nilai pada K=3 | Interpretasi |
|---|---|---|
| **Elbow Method** | Titik infleksi di K=3 | Penambahan K setelah 3 tidak signifikan kurangi inertia |
| **Silhouette Score** | **0,298** (puncak di K=3) | Kohesi intra-klaster terbaik pada K=3 |
| **Davies-Bouldin Index** | Minimum di K=3 | Separasi antar-klaster terbaik pada K=3 |

### Kesimpulan: **K = 3 Optimal** ✓

Ketiga metode secara konsisten menunjukkan K=3 sebagai jumlah klaster yang paling representatif untuk data Kabupaten Sleman.

---

# SLIDE 7 — VALIDASI: DENDROGRAM HIERARKI

## Hierarchical Clustering (Ward Linkage)

![Dendrogram Hierarki](output/figures/03_dendrogram_hierarki.png)

### Pembacaan Dendrogram

- **Metode:** Ward Linkage (meminimalkan varians dalam klaster)
- **Jarak:** Euclidean pada fitur Z-Score
- **Pemotongan di K=3:** Menghasilkan pengelompokan yang konsisten dengan K-Means

### Adjusted Rand Index (ARI): **0,796**

> ARI = 0,796 menunjukkan **konsistensi tinggi** antara K-Means dan Hierarchical Clustering. Nilai mendekati 1,0 berarti kedua metode menghasilkan pengelompokan yang hampir identik.

**Satu-satunya perbedaan:** Kapanewon **Sleman** ditempatkan di klaster berbeda oleh kedua metode, mengindikasikan karakter campuran (peri-urban transisional).

---

# SLIDE 8 — KORELASI ANTAR FITUR

## Heatmap Korelasi

![Korelasi Fitur](output/figures/01_korelasi_fitur.png)

### Temuan Utama Korelasi

| Pasangan Fitur | Korelasi | Makna |
|---|---|---|
| `kepadatan` ↔ `sekolah_per_km2` | Positif kuat | Wilayah padat penduduk → sekolah/km² lebih banyak |
| `kepadatan` ↔ `desa_PT` | Positif sedang | Kawasan urban → perguruan tinggi lebih banyak |
| `sd_per10k` ↔ `smp_per10k` | Positif | Kapasitas pendidikan dasar-menengah berkorelasi |
| `kepadatan` ↔ `sd_per10k` | Negatif | Daerah padat → rasio SD/penduduk justru lebih rendah (efek denominasi) |
| `porsi_madrasah` ↔ `kepadatan` | Negatif | Madrasah lebih dominan di daerah perdesaan |

> Korelasi negatif antara kepadatan dan rasio sekolah/10.000 jiwa menunjukkan bahwa kawasan perkotaan, meski memiliki lebih banyak sekolah secara absolut, justru melayani lebih banyak penduduk per unit sekolahnya — potensi kekurangan akses di kawasan padat.

---

# SLIDE 9 — HASIL PCA BIPLOT

## Principal Component Analysis

![PCA Biplot Klaster](output/figures/05_pca_biplot_klaster.png)

### Variansi yang Dijelaskan

| Komponen | Variansi |
|---|---|
| **PC1** | **45,5%** |
| **PC2** | **24,9%** |
| **Total (PC1+PC2)** | **70,4%** |

> **70,4% variansi** dapat dijelaskan hanya dengan 2 komponen utama — ini membuktikan bahwa 9 fitur asli dapat dikompresi menjadi 2 dimensi dengan kehilangan informasi yang minimal.

### Interpretasi Sumbu

| Sumbu | Arah Positif | Arah Negatif |
|---|---|---|
| **PC1** (45,5%) | Perkotaan: kepadatan tinggi, sekolah/km², desa_PT | Perdesaan: rasio SD/10k tinggi, porsi madrasah |
| **PC2** (24,9%) | Laju pertumbuhan cepat, rasio TK/SMP tinggi | Rasio sekolah & madrasah tinggi (layanan mapan) |

**PC1 merepresentasikan gradien urban-rural** — sumbu terpenting dalam membedakan tipologi kapanewon di Sleman.

---

# SLIDE 10 — PERINGKAT KAPANEWON

## Distribusi Kepadatan & Rasio Sekolah

![Peringkat Kepadatan dan Sekolah](output/figures/04_peringkat_kepadatan_dan_sekolah.png)

### Kapanewon dengan Nilai Ekstrem

**Kepadatan Tertinggi:**
1. **Depok** — kawasan kampus UGM/UNY, terpadat di Sleman
2. **Mlati** — koridor barat berbatasan Kota Yogyakarta
3. **Gamping** — pertumbuhan komersial pesat

**Rasio SD/10.000 Jiwa Tertinggi:**
1. **Cangkringan** — kapanewon perdesaan lereng Merapi, jumlah SD tinggi relatif terhadap populasi kecil
2. **Pakem** — kawasan wisata pegunungan
3. **Prambanan** — perdesaan timur, warisan budaya

> Pola ini mengkonfirmasi bahwa **rasio sekolah/penduduk berbanding terbalik dengan kepadatan** — kapanewon perkotaan memiliki sekolah lebih banyak secara absolut, namun kapanewon perdesaan lebih "kaya" dalam rasio sekolah per kapita.

---

# SLIDE 11 — PROFIL KLASTER

## Radar Chart & Heatmap Z-Score

![Profil Klaster Radar dan Bar](output/figures/06_profil_klaster_radar_dan_bar.png)

### Ringkasan Profil Tiga Klaster

| Karakteristik | 🔴 Perkotaan Padat | 🔵 Peri-urban / Transisi | 🟢 Perdesaan |
|---|---|---|---|
| **Jumlah kapanewon** | 4 | 6 | 7 |
| **Kepadatan rata-rata** | 3.384 jiwa/km² | — | 1.108 jiwa/km² |
| **Laju pertumbuhan** | 0,42% / tahun | **1,43% / tahun** ← TERTINGGI | — |
| **Rasio sekolah/10rb** | Rendah (efek denominasi) | **TERENDAH** ← Kritis | Tertinggi |
| **Desa dengan PT** | Rata-rata 2,75 desa | Rendah | Sangat rendah |
| **Porsi madrasah** | Rendah | Sedang | **Tertinggi** |

### Anggota Klaster

| Klaster | Kapanewon |
|---|---|
| 🔴 **Perkotaan Padat** | Gamping, Mlati, Depok, Ngaglik |
| 🔵 **Peri-urban / Transisi** | Seyegan, Godean, Berbah, Kalasan, Ngemplak, Sleman |
| 🟢 **Perdesaan** | Moyudan, Minggir, Prambanan, Tempel, Turi, Pakem, Cangkringan |

---

# SLIDE 12 — PETA KOROPLETH SLEMAN

## Distribusi Spasial Tipologi Kapanewon

![Peta Choropleth Sleman](output/figures/08_peta_choropleth_sleman.png)

### Pola Spasial: Struktur Konsentris

```
              ┌─────────────────────────────────┐
              │  UTARA: Lereng Merapi            │
              │  🟢 PERDESAAN (Pakem, Cangkringan│
              │     Turi)                        │
              │                                 │
              │  BARAT: 🟢 Moyudan, Minggir      │
     ─────────┼──────────────────────────────────┼─────────
      Kulon   │  TENGAH: 🔵 PERI-URBAN            │  TIMUR:
      Progo   │  Seyegan, Godean, Sleman,        │  🟢
              │  Ngemplak, Kalasan, Berbah       │  Prambanan
              ├──────────────────────────────────┤
              │  SELATAN: 🔴 PERKOTAAN PADAT      │
              │  Gamping, Mlati, Depok, Ngaglik  │
              └───────────────┬──────────────────┘
                              │ berbatasan langsung
                     KOTA YOGYAKARTA
```

### Makna Pola Konsentris

Pola ini mencerminkan **proses suburbanisasi** yang terjadi secara alami:
- Kawasan perkotaan padat terbentuk di koridor selatan sejak lama (proximity ke Kota Yogya)
- Sabuk peri-urban merupakan **frontier pertumbuhan** saat ini
- Kawasan perdesaan di barat-utara-timur masih relatif terisolasi

---

# SLIDE 13 — KUADRAN PRIORITAS KEBIJAKAN

## Pertumbuhan Penduduk vs. Rasio Layanan Pendidikan

![Kuadran Pertumbuhan vs Layanan](output/figures/07_kuadran_pertumbuhan_vs_layanan.png)

### Interpretasi Empat Kuadran

| Kuadran | Karakteristik | Implikasi Kebijakan |
|---|---|---|
| **I — Prioritas Utama** _(tumbuh cepat + layanan rendah)_ | Pertumbuhan tinggi, rasio sekolah/10k rendah | ⚠️ **Tambah kapasitas sekolah segera** |
| **II — Layanan Mapan** _(tumbuh cepat + layanan tinggi)_ | Pertumbuhan tinggi, rasio sekolah/10k tinggi | ✅ Pantau dan pertahankan |
| **III — Perlu Revitalisasi** _(tumbuh lambat + layanan rendah)_ | Pertumbuhan rendah/stagnasi, layanan kurang | 🔄 Evaluasi efisiensi sekolah |
| **IV — Surplus Kapasitas** _(tumbuh lambat + layanan tinggi)_ | Pertumbuhan lambat, banyak sekolah | 📉 Konsolidasi & efisiensi |

### Kapanewon Prioritas Utama (Kuadran I)

> Kapanewon dengan **pertumbuhan cepat sekaligus rasio sekolah terendah** — memerlukan intervensi paling mendesak:

1. **Berbah** — pertumbuhan pesat, kawasan industri berkembang
2. **Ngemplak** — ekspansi permukiman cepat, dekat ring road
3. **Kalasan** — pertumbuhan komersial-residensial
4. **Seyegan** — peri-urban barat, tekanan dari Kota Yogya
5. **Godean** — pertumbuhan simpul logistik barat

---

# SLIDE 14 — KESIMPULAN

## Temuan Utama

### 1. Tipologi Tiga Klaster Teridentifikasi dengan Jelas
Kabupaten Sleman secara objektif terbagi menjadi **3 tipologi berbeda** dengan Silhouette Score = 0,298 dan ARI K-Means vs Ward = 0,796 (konsistensi tinggi).

### 2. Pola Spasial Konsentris
Distribusi tipologi mengikuti **gradien urban-rural konsentris** dari selatan (perkotaan) → tengah (peri-urban transisi) → barat/utara/timur (perdesaan), mencerminkan proses suburbanisasi yang masih berlangsung.

### 3. Ketimpangan Distribusi Fasilitas
- Kawasan **perkotaan padat**: sekolah banyak secara absolut, namun rasio per kapita rendah akibat kepadatan tinggi
- Kawasan **peri-urban**: tumbuh PALING CEPAT namun memiliki rasio sekolah/10.000 jiwa TERENDAH — celah layanan yang kritis
- Kawasan **perdesaan**: rasio sekolah/penduduk tertinggi, namun pertumbuhan lambat dan akses ke pendidikan tinggi sangat terbatas

### 4. PC1 Sebagai Gradien Urban-Rural
PC1 menjelaskan 45,5% variansi dan secara tegas memisahkan dimensi urban (kepadatan, sekolah/km², desa_PT) dari dimensi rural (SD/10k, porsi madrasah) — mengkonfirmasi dominasi gradien spasial dalam membentuk tipologi.

---

## Implikasi untuk Perencanaan

```
Jangka Pendek (0–2 tahun):
  → Percepat pembangunan sekolah dasar & menengah di 5 kapanewon peri-urban
  → Prioritaskan: Berbah, Ngemplak, Kalasan, Seyegan, Godean

Jangka Menengah (2–5 tahun):
  → Rencanakan distribusi fasilitas berbasis proyeksi pertumbuhan penduduk
  → Evaluasi efisiensi sekolah di kapanewon perdesaan (surplus kapasitas)

Jangka Panjang (5–10 tahun):
  → Susun Rencana Induk Fasilitas Pendidikan Kabupaten Sleman
  → Integrasikan analisis tipologi ke dalam RTRW Kabupaten Sleman
```

---

# SLIDE 15 — REKOMENDASI KEBIJAKAN

## Rekomendasi Spesifik per Klaster

### 🔴 Perkotaan Padat (Gamping, Mlati, Depok, Ngaglik)
- **Masalah:** Tekanan penduduk tinggi, rasio sekolah/10.000 jiwa rendah
- **Rekomendasi:**
  - Dorong sekolah swasta dan perguruan tinggi untuk ekspansi kapasitas
  - Terapkan standar rasio kelas-murid yang ketat
  - Fasilitasi program antar-wilayah (lintas kapanewon) untuk akses pendidikan

### 🔵 Peri-urban / Transisi (Seyegan, Godean, Berbah, Kalasan, Ngemplak, Sleman)
- **Masalah:** Pertumbuhan tercepat, infrastruktur pendidikan belum mengikuti
- **Rekomendasi:**
  - **Prioritas utama:** Percepatan pembangunan SD dan SMP negeri baru
  - Siapkan lahan untuk fasilitas pendidikan dalam RDTR kawasan peri-urban
  - Kembangkan sistem transportasi untuk akses antar-kapanewon

### 🟢 Perdesaan (Moyudan, Minggir, Prambanan, Tempel, Turi, Pakem, Cangkringan)
- **Masalah:** Surplus kapasitas SD, namun akses ke SMA dan PT terbatas
- **Rekomendasi:**
  - Evaluasi dan pertimbangkan merger/regrouping sekolah dasar yang kekurangan murid
  - Tingkatkan akses ke pendidikan menengah atas melalui beasiswa atau transportasi
  - Kembangkan SMK berbasis potensi lokal (pertanian, pariwisata, hortikultura)

---

# SLIDE 16 — KETERBATASAN & AGENDA RISET LANJUTAN

## Keterbatasan Penelitian

| Keterbatasan | Dampak | Solusi Potensial |
|---|---|---|
| Data satu titik waktu (2021) | Tidak dapat analisis tren multi-tahun | Gunakan panel data 2015–2023 |
| Agregasi level kapanewon | Menyembunyikan variasi antar-kalurahan | Analisis hingga level kalurahan/desa |
| Silhouette Score = 0,298 | Separasi klaster sedang (bukan kuat) | Uji metode klaster alternatif (DBSCAN, GMM) |
| Tidak ada data kualitas pendidikan | Hanya kuantitas fasilitas, bukan mutu | Tambahkan data nilai UN, akreditasi |
| GeoJSON tidak menyertakan batas lengkap | Visualisasi peta menggunakan estimasi batas | Gunakan data BPS resmi shapefile |

## Agenda Riset Lanjutan

1. **Analisis multi-temporal** — perubahan tipologi antar tahun (2015, 2018, 2021, 2024)
2. **Faktor determinan** — regresi spatial untuk mengidentifikasi penyebab ketimpangan layanan
3. **Integrasi kualitas** — skor akreditasi, nilai rata-rata, rasio guru-murid
4. **Skala kalurahan** — analisis hingga level 86 kalurahan untuk resolusi lebih tinggi
5. **Pemodelan proyeksi** — simulasi kebutuhan sekolah 2030 berbasis pertumbuhan penduduk

---

# SLIDE 17 — DAFTAR PUSTAKA & SUMBER DATA

## Sumber Data Utama

| No | Sumber | Akses |
|---|---|---|
| 1 | BPS Kabupaten Sleman — *Kabupaten Sleman Dalam Angka 2022* | slemankab.bps.go.id |
| 2 | Kemendikbud — *Data Pokok Pendidikan (Dapodik) 2021* | kemdikbud.go.id |
| 3 | BPS RI — *Sensus Penduduk 2020 (SP2020)* | bps.go.id |
| 4 | BPS RI — *Potensi Desa (Podes) 2021* | bps.go.id |
| 5 | HDX–BPS — Batas Wilayah Kapanewon Sleman | github.com/JfrAziz/indonesia-district |
| 6 | Batas Luar Kabupaten Sleman | github.com/mahendrayudha/indonesia-geojson |

## Referensi Metodologi

| No | Referensi |
|---|---|
| 1 | MacQueen, J. (1967). *Some methods for classification and analysis of multivariate observations.* Proc. 5th Berkeley Symposium. |
| 2 | Ward, J.H. (1963). *Hierarchical grouping to optimize an objective function.* JASA, 58(301), 236–244. |
| 3 | Rousseeuw, P.J. (1987). *Silhouettes: A graphical aid to the interpretation and validation of cluster analysis.* Journal of Computational and Applied Mathematics, 20, 53–65. |
| 4 | Davies, D.L. & Bouldin, D.W. (1979). *A cluster separation measure.* IEEE PAMI, 1(2), 224–227. |
| 5 | Hotelling, H. (1933). *Analysis of a complex of statistical variables into principal components.* Journal of Educational Psychology, 24(6), 417–441. |

---

# SLIDE 18 — PENUTUP

## Terima Kasih

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   "Data adalah bahasa baru perencanaan kota.            ║
║    Klasterisasi bukan hanya statistik —                 ║
║    ia adalah cara kita mendengar cerita                 ║
║    yang tersembunyi di balik angka."                    ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

### Ringkasan Cepat

- ✅ **K=3 optimal** — Perkotaan Padat, Peri-urban, Perdesaan
- ✅ **ARI = 0,796** — K-Means & Hierarchical konsisten
- ✅ **70,4% variansi** dijelaskan PC1+PC2
- ⚠️ **5 kapanewon peri-urban** = zona prioritas intervensi
- 🗺️ **Pola konsentris** mengkonfirmasi dinamika suburbanisasi Sleman

### Pertanyaan & Diskusi

> *Kami siap mendiskusikan metodologi, temuan, dan implikasi kebijakan.*

---

## Lampiran: Lokasi File Proyek

```
tugas-besar-analitika-perkotaan/
├── data/
│   ├── raw/                          ← Data sumber asli
│   │   ├── [Query Builder_Sekolah].xlsx
│   │   ├── [Query Builder_Penduduk].xlsx
│   │   ├── sleman_kecamatan.geojson
│   │   └── Sleman.geojson
│   └── processed/                    ← Hasil olahan
│       ├── dataset_kapanewon_2021.csv
│       ├── hasil_klaster_kapanewon.csv
│       └── ringkasan_profil_klaster.csv
├── notebooks/
│   └── analisis_klaster_kapanewon_sleman.ipynb  ← Notebook utama
├── output/
│   └── figures/                      ← 8 visualisasi (300 DPI)
│       ├── 01_korelasi_fitur.png
│       ├── 02_evaluasi_jumlah_klaster.png
│       ├── 03_dendrogram_hierarki.png
│       ├── 04_peringkat_kepadatan_dan_sekolah.png
│       ├── 05_pca_biplot_klaster.png
│       ├── 06_profil_klaster_radar_dan_bar.png
│       ├── 07_kuadran_pertumbuhan_vs_layanan.png
│       └── 08_peta_choropleth_sleman.png
└── presentasi.md                     ← File ini
```

---

*Dibuat dengan Analitika Perkotaan Pipeline · Kabupaten Sleman 2021 · © 2026*
