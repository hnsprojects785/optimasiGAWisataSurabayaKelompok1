# Optimasi Rute Wisata Surabaya Menggunakan Algoritma Genetika

Aplikasi berbasis **Streamlit** untuk mengoptimalkan urutan kunjungan tempat wisata di Kota Surabaya menggunakan **Algoritma Genetika (Genetic Algorithm)** dengan metode:

- Roulette Wheel Selection
- Cycle Crossover (CX)
- Inversion Mutation

Aplikasi mendukung penggunaan data bawaan maupun upload data dalam format Excel (.xlsx).

---

## Fitur

- Optimasi rute wisata (Open TSP)
- Upload data wisata (.xlsx)
- Menampilkan proses Algoritma Genetika setiap generasi
- Visualisasi hasil optimasi
- Grafik konvergensi
- Statistik perjalanan
- Visualisasi matriks jarak

---

## Teknologi

- Python
- Streamlit
- NumPy
- Pandas
- Plotly
- OpenPyXL
- Matplotlib

---

## Struktur Project

```
.
├── tsp.py
├── requirements.txt
├── README.md
└── contoh_data.xlsx (opsional)
```

---

## Instalasi

Clone repository

```bash
git clone https://github.com/username/nama-repository.git
cd nama-repository
```

Install dependency

```bash
pip install -r requirements.txt
```

Jalankan aplikasi

```bash
streamlit run tsp.py
```

---

## Format Data

File Excel harus memiliki dua sheet.

### Sheet 1

**Tabel Daftar Wisata**

| No | Variabel | Nama Tempat Wisata | Kategori | Waktu |
|----|-----------|--------------------|-----------|--------|
|1|x1|Universitas Airlangga|Titik Awal|0|
|2|x2|Kenjeran Park|Wisata Pantai|4|

---

### Sheet 2

**Matriks**

Berisi matriks waktu tempuh (menit) antar seluruh lokasi.

Ukuran matriks harus sesuai dengan jumlah lokasi wisata.

---

## Parameter Algoritma

- Ukuran Populasi
- Maksimum Generasi
- Crossover Rate (Pc)
- Mutation Rate (Pm)
- Random Seed (opsional)

---

## Hasil

Aplikasi menghasilkan:

- Rute terbaik
- Total waktu perjalanan
- Detail setiap generasi
- Grafik konvergensi
- Visualisasi rute

---

## Lisensi

Project ini dibuat untuk keperluan penelitian dan tugas akhir.
