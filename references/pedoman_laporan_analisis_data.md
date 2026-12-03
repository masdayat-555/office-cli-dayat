# PEDOMAN KHUSUS LAPORAN ANALISIS DATA (FORMAT TUGAS KULIAH)
**Ekosistem Office-CLI: Standar Laporan EDA Berbasis Colab / Jupyter / Python**

---

## 1. PRINSIP UTAMA & RUANG LINGKUP
Pedoman ini mengatur penyusunan **Laporan Tugas Analisis Data (Exploratory Data Analysis / EDA)** dari sumber notebook Google Colab, Jupyter (`.ipynb`), maupun skrip analisis non-Colab. Dokumen disusun menggunakan **Format Tugas** (bukan skripsi, bukan jurnal IMRaD, bukan makalah ber-cover).

**Kaidah Mutlak:**
1. **Engine Penulisan:** Wajib 100% menggunakan `officecli` (`create`, `batch --input`, `set`, `close`, `validate`). Dilarang memakai `python-docx`.
2. **Tanpa Cover:** Tidak ada halaman sampul. Dokumen langsung dimulai dari identitas di paling atas halaman 1.
3. **Warna Teks Wajib Hitam (`#000000`):** Seluruh judul, subjudul, caption, dan isi teks wajib hitam pekat (`000000`). Dilarang teks biru atau warna aksen lain.
4. **Anti-Yapping & Ramah Awam:** Bagian utama disajikan dengan bahasa naratif seperti seorang analis menyampaikan laporan, agar mudah dipahami pembaca awam. Hindari bullet list berlebihan jika dapat ditulis dalam paragraf mengalir.

---

## 2. STRUKTUR DOKUMEN BAKU (URUTAN WAJIB)

```text
[HALAMAN 1: IDENTITAS LANGSUNG DI ATAS + NARASI UTAMA]
├── Nama : Andi Pratama                 (bold, 12pt, hitam, align left)
├── NIM  : 20990001                     (bold, 12pt, hitam, align left)
├── Mata Kuliah : Analitika Data Bisnis (bold, 12pt, hitam, align left)
├── [1 baris kosong / enter]            (pemisah wajib sebelum judul isi)
│
├── ANALISIS LAPORAN [TOPIK DATASET]    (center, bold, 13pt, hitam)
│   ├── 1. Gambaran Umum & Sumber Data  (paragraf naratif: sebut sumber, link, identitas riset, objek)
│   │      └── Grafik Bersih 1 + Caption
│   ├── 2. Kinerja Utama / Kategori     (paragraf naratif analis + Grafik Bersih)
│   ├── 3. Pola Waktu / Tren            (paragraf naratif analis + Grafik Bersih)
│   └── 4. Perilaku / Segmen / Metode   (paragraf naratif analis + Grafik Bersih)
│
[HALAMAN BARU: LAMPIRAN BUKTI PENGERJAAN]
└── LAMPIRAN BUKTI PENGERJAAN (GOOGLE COLAB / PYTHON)  (pageBreakBefore=true)
    ├── 1. [Judul Langkah 1]
    │      ├── [Screenshot 1x Run Sel/Kode]
    │      └── Jawaban: [1-2 kalimat lugas]
    └── N. [Judul Langkah N] ...
```

---

## 3. ATURAN KONTEN PER BAGIAN

### 3.1 Identitas Atas (Tanpa Placeholder)
- Letakkan langsung di baris paling atas halaman 1 tanpa judul dokumen tambahan di atasnya.
- Gunakan data identitas pengguna yang valid (contoh samaran: `Andi Pratama` / `20990001` / `Analitika Data Bisnis`).
- Wajib sisipkan **1 baris kosong (`""`)** setelah baris identitas terakhir sebelum masuk ke judul laporan.

### 3.2 Bagian Depan: Narasi Laporan untuk Awam + Grafik Bersih
1. **Paragraf Pembuka Wajib Memuat:**
   - **Sumber data & tautan:** Misal platform Kaggle beserta judul dan URL lengkapnya (contoh fiktif: *Analisis Penjualan Buku Nusantara*, `https://www.kaggle.com/code/rakawijaya-demo/penjualan-buku-eda/input`).
   - **Identitas riset:** Nama peneliti/pembuat notebook, nama akun, atau lembaga pengumpul data (contoh fiktif: disusun oleh *Raka Wijaya* dengan akun `@rakawijaya_demo` dari data *Komunitas Literasi Nusantara*).
   - **Objek yang diteliti:** Apa yang diamati, periode waktu, serta jumlah transaksi/catatan (contoh fiktif: *850 transaksi penjualan buku periode Januari–April 2025*).
2. **Gaya Bahasa:** Mengalir seperti analis bisnis memaparkan temuan kepada pimpinan/awam. Jangan menuliskan istilah kode (`df.info()`, `float64`, `groupby`, `crosstab`).
3. **Grafik Bersih:** Gunakan grafik murni hasil visualisasi (`grafik_bersih/`) **tanpa potongan kode dan tanpa tanda eksekusi Colab/terminal**.

### 3.3 Bagian Belakang: Lampiran Bukti Pengerjaan (1 Screenshot = 1 Kali Run)
- Dimulai pada **halaman baru** (`pageBreakBefore: "true"`).
- **1 gambar = 1 kali run (1 sel)** agar mudah dibaca. Gunakan skrip bawaan:
  ```powershell
  python "<path_skill>\scripts\render_colab_cells.py" --ipynb "notebook.ipynb" --out-dir "./assets" --mode both
  ```
- Untuk proyek **non-Colab** (skrip Python/R biasa), tangkapan layar dapat berupa 1 blok perintah terminal/skrip + outputnya.
- Tepat di bawah setiap gambar, tulis `Jawaban:` secara singkat, lugas, dan tegas.

---

## 4. CATATAN KEAMANAN & DATA FIKTIF (UNTUK PENYUSUNAN ASET/CONTOH)
- Saat membuat contoh atau menguji template, **dilarang mencantumkan data riil tugas pengguna**.
- Jika perlu menguji grafik pada contoh fiktif, duplikat dataset atau bangkitkan data tiruan terlebih dahulu, jalankan kode pada data fiktif tersebut, lalu gunakan hasilnya.

---

## 5. KONFIGURASI OFFICECLI STANDAR
- **Margin:** Narrow `1.27cm` di semua sisi, kertas A4 (`21.0cm` × `29.7cm`).
- **Font & Warna:** `Times New Roman`, isi `12pt`, caption `10pt italic`, warna `000000` di seluruh elemen.
- **Eksekusi Batch:** Simpan array perintah JSON ke file sementara (`encoding="utf-8"`) lalu jalankan `officecli batch doc.docx --input batch.json` untuk menghindari batas panjang argumen command line Windows.
