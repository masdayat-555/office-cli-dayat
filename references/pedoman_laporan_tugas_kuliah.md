# PEDOMAN PENYUSUNAN LAPORAN TUGAS KULIAH & PAPER AKADEMIK
**Ekosistem Office-CLI: Standar Format Tugas Mandiri & Rancangan Solusi IT**

---

## 1. PENDAHULUAN & RUANG LINGKUP
Pedoman ini mengatur tata cara penulisan dan struktur baku dokumen laporan tugas kuliah (*Course Assignment / Paper / Mini Project Report*) untuk mahasiswa program sarjana bidang Informatika, Sistem Informasi, dan Teknik Komputer. 

Pedoman ini melengkapi pedoman karya tulis formal lain yang ada pada ekosistem `office-cli`:
- **Skripsi / TA / Monograf:** Menggunakan 5 bab lengkap dengan pengesahan dan persetujuan.
- **Jurnal SINTA / Scopus:** Menggunakan struktur IMRaD ketat tanpa kata "BAB" dan *Continuous Flow*.
- **Laporan Praktikum Lab (LHP):** Khusus laporan per modul praktikum laboratorium komputasi.
- **Laporan Tugas Kuliah (Pedoman Ini):** Format paper/makalah tugas terstruktur, ringkas, profesional, berbasis solusi terapan nyata (*evidence-based solution*), memuat cover resmi institusi, tabel evaluasi proyek, dan langsung menjabarkan butir penugasan inti dosen pengampu.

---

## 2. FORMAT FISIK & TATA LETAK DOKUMEN

### 2.1 Kertas dan Batas Tepi (Margin)
- **Ukuran Kertas:** A4 ($21{,}0\text{ cm} \times 29{,}7\text{ cm}$).
- **Margin Halaman:**
  - Atas (*Top*): $2{,}54\text{ cm}$ (1 inci) atau $3{,}0\text{ cm}$.
  - Bawah (*Bottom*): $2{,}54\text{ cm}$ (1 inci) atau $3{,}0\text{ cm}$.
  - Kiri (*Left*): $2{,}54\text{ cm}$ (1 inci) atau $3{,}0\text{ cm}$.
  - Kanan (*Right*): $2{,}54\text{ cm}$ (1 inci) atau $3{,}0\text{ cm}$.

### 2.2 Tipografi & Perataan Paragraf
- **Jenis Font Naskah:** *Times New Roman* (atau *Cambria* bila disyaratkan khusus).
- **Ukuran Huruf:**
  - Judul Cover: $14\text{ pt} - 16\text{ pt}$, **Bold**, Huruf Kapital, Tengah (*Center*).
  - Judul Sub-Bab / Bagian: $12\text{ pt}$, **Bold**, Perataan Kiri (*Left*).
  - Teks Isi (*Body Text*): $12\text{ pt}$, Normal, Spasi $1{,}15\times$ atau $1{,}5\times$, Rata Kanan-Kiri (*Justified*).
  - Spasi Antar Paragraf: *Space After* $4\text{ pt} - 6\text{ pt}$ (tanpa baris kosong ganda).
  - Keterangan Tabel / Gambar (*Caption*): $10\text{ pt} - 11\text{ pt}$, *Italic*, Perataan Tengah (*Center*).

---

## 3. STRUKTUR BAKU LAPORAN TUGAS KULIAH

```text
[HALAMAN 1: COVER RESMI]
├── Judul Tugas / Nama Proyek (Kapital, Bold, Center)
├── Kategori Tugas & Mata Kuliah (Misal: TUGAS MANDIRI / UTS / PERTEMUAN X)
├── Sub-Judul / Topik Solusi IT
├── Logo Institusi / Kampus (Proporsional di Tengah)
├── Identitas Penyusun:
│   ├── "Disusun Oleh :"
│   └── Nama Mahasiswa / NIM
└── Lembaga Institusi (Bawah Mentok):
    ├── FAKULTAS [NAMA FAKULTAS]
    ├── PROGRAM STUDI [NAMA PRODI]
    ├── [NAMA PERGURUAN TINGGI]
    ├── [KOTA KAMPUS]
    └── [TAHUN PENYUSUNAN]

[HALAMAN 2: NASKAH UTAMA (DIAWALI PAGE BREAK)]
├── Header Judul Naskah & Topik
├── Tabel Identitas & Ringkasan Evaluasi Tugas:
│   ├── Komponen Evaluasi | Deskripsi Ringkasan Solusi
│   └── (Memetakan masalah, model layanan, metode, indikator, mahasiswa, kampus)
├── 1. Deskripsi Permasalahan Lapangan
│   └── Poin keluhan nyata dan berulang (format a, b, c bold)
├── 2. Analisis Kebutuhan Solusi IT
│   ├── A. Analisis Komponen Problem Statement (Tabel)
│   ├── B. Rumusan Problem Statement & Pertanyaan Masalah
│   ├── C. Analisis Pemangku Kepentingan (Stakeholders Table)
│   ├── D. Kebutuhan Pengguna (User Requirements Table UR-01 .. UR-08)
│   ├── E. Kebutuhan Data (Data Requirements Karakteristik 5V Big Data Table)
│   └── F. Kebutuhan Fungsional (FR) & Non-Fungsional (NFR)
└── 3. Purwarupa Solusi IT (Prototype Implementation)
    ├── 3.1 Gambaran Umum & Arsitektur Purwarupa
    ├── 3.2 Tampilan Antarmuka Layar (Screenshots 300 DPI High-Res)
    │   ├── Gambar 1: Dasbor Eksekutif & Keterangan Layar
    │   ├── Gambar 2: Monitoring Geospasial GIS & Keterangan Layar
    │   ├── Gambar 3: Aplikasi Mobile Driver & Keterangan Layar
    │   └── Gambar 4: Portal Layanan Warga & Keterangan Layar
    ├── 3.3 Matriks Keterunutan Rancangan (Traceability Matrix)
    └── 3.4 Skenario Pengujian Awal Pengguna (User Testing Scenario)
```

---

## 4. ATURAN PENULISAN TABEL, GAMBAR, DAN NOTASI TEKNIS

### 4.1 Standar Tabel
- Tabel menggunakan garis tepi (*bordered grid*) rapi dengan baris judul (*header row*) diberi latar belakang abu-abu muda (`#F2F2F2` atau `#E5E7EB`) dan teks cetak tebal (*bold*).
- Setiap tabel wajib disertai penomoran dan keterangan di bagian atas atau bawah tabel secara konsisten, contoh:
  *Tabel 1. Analisis Komponen Problem Statement Sistem Layanan*

### 4.2 Standar Gambar (*Anti-Burik & Lossless*)
- Tangkapan layar (*screenshot*) purwarupa web atau diagram sistem wajib memiliki ketajaman visual tinggi (resolusi asli minimal 300 DPI, format PNG lossless).
- Gambar diletakkan di posisi tengah (*Center*), dengan lebar proporsional (maksimal 15,5 cm untuk tampilan web desktop dan 9-10 cm untuk tampilan mobile).
- Setiap gambar wajib diberi nomor dan *caption* berformat miring (*Italic*) di bawah gambar, contoh:
  *Gambar 1. Antarmuka Dasbor Eksekutif & Analitik Big Data (300 DPI)*

### 4.3 PEMBERANTASAN RAW LATEX & SIMBOL RUSAK (STRICT DIRECTIVE)
> [!CAUTION]
> **DILARANG KERAS MEMBIARKAN TEKS RAW LATEX (`$\rightarrow$`, `\times`, `\sigma`, `$...$`) TERCETAK PADA DOKUMEN WORD.**
> - Seluruh alur relasi keterunutan (*traceability*) wajib menggunakan karakter panah **Unicode murni**: `→` (U+2192).
> - Seluruh bullet poin menggunakan karakter **Unicode murni**: `•` (U+2022).
> - Seluruh operasi perkalian menggunakan karakter **Unicode murni**: `×` (U+00D7).
> - Contoh format keterunutan yang benar:
>   `• UR-01 & UR-02 → UC-01 (Analisis Kinerja Eksekutif) → FR-02 → Layar 1 (Dasbor Eksekutif)`

---

## 5. PANDUAN PENYIMPANAN TEMPLATE DAN INTEGRASI
Template master netral disimpan pada direktori:
`templates/template_laporan_tugas.docx`

Seluruh teks identitas mahasiswa (`[NAMA MAHASISWA]`, `[NIM]`) dan institusi (`[FAKULTAS]`, `[PROGRAM STUDI]`, `[NAMA PERGURUAN TINGGI]`) dipertahankan dalam wujud *placeholder* kurung siku agar dapat dipakai secara fleksibel dan netral lintas semester maupun institusi pendidikan tinggi.

