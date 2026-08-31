# Proyek Analisis Data: E-Commerce Public Dataset

Repositori ini berisi proyek akhir analisis data menggunakan E-Commerce Public Dataset sesuai dengan kriteria penilaian submission Dicoding (Target Bintang 5).

---

## 🎯 Pertanyaan Bisnis (SMART)
1. **Kategori Produk & Revenue:** Kategori produk manakah yang menyumbang volume penjualan dan pendapatan (*revenue*) tertinggi pada platform selama periode transaksi tahun 2023?
2. **Distribusi Geografis:** Bagaimana distribusi geografis pelanggan di berbagai kota/negara bagian, dan kota mana yang memiliki konsentrasi transaksi tertinggi untuk optimalisasi logistik?
3. **RFM Customer Segmentation:** Bagaimana segmentasi pelanggan berdasarkan parameter *Recency*, *Frequency*, dan *Monetary* (RFM) untuk merumuskan strategi retensi pelanggan yang tepat sasaran?

---

## 📁 Struktur Direktori Proyek

```text
submission/
├── dashboard/
│   ├── main_data.csv        # Dataset bersih siap pakai untuk dashboard
│   └── dashboard.py         # Skrip aplikasi Streamlit interaktif
├── data/
│   ├── customers_dataset.csv
│   ├── orders_dataset.csv
│   ├── order_items_dataset.csv
│   ├── order_reviews_dataset.csv
│   ├── products_dataset.csv
│   └── product_category_name_translation.csv
├── notebook.ipynb           # Notebook analisis data lengkap (Data Wrangling, EDA, Visualisasi, RFM)
├── README.md                # Panduan instalasi dan deskripsi proyek
├── requirements.txt         # Daftar pustaka (dependencies) Python
└── url.txt                  # URL deployment Streamlit Community Cloud
```

---

## 🚀 Panduan Menjalankan Proyek Secara Lokal

### 1. Buat Virtual Environment (Opsional tapi Disarankan)
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Instalasi Dependencies
```bash
pip install -r requirements.txt
```

### 3. Menjalankan Dashboard Streamlit
```bash
streamlit run dashboard/dashboard.py
```
Aplikasi dashboard akan otomatis terbuka pada peramban web di alamat `http://localhost:8501`.

---

## 🌟 Fitur Dashboard
- **Filter Rentang Waktu & Lokasi Kota Interaktif** pada sidebar.
- **Ringkasan Metrik Bisnis Utama:** Total Pesanan, Total Pendapatan, Rata-rata Skor Review, dan Total Pelanggan Unik.
- **Tab 1: Kategori Produk & Trend Penjualan:** Visualisasi Top 5 kategori terlaris & tren pesanan bulanan.
- **Tab 2: Analisis Geografis:** Distribusi pesanan per kota & pemetaan interaktif.
- **Tab 3: Analisis Lanjutan (RFM Analysis):** Distribusi Recency, Frequency, Monetary serta tabel pelanggan bernilai tertinggi (*Best Customers*).

---
*Dibuat oleh Muhammad Izzul Islam*
