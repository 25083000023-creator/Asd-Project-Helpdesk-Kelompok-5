# Asd-Project-Helpdesk-Kelompok-5

Project Semester Algoritma dan Struktur Data, Program Studi Sistem Informasi, FTI Universitas Merdeka Malang, Semester 3, Tahun Ajaran 2026/2027.

## 1. Nama & Anggota Kelompok

**Sistem Helpdesk / Tiket Layanan, Kelompok 5**

| No | Nama | NIM | Username GitHub |
|----|------|-----|-----------------|
| 1 | [Nama Anggota 1] | 25083000023 | 25083000023-creator |
| 2 | [Nama Anggota 2] | 25083000071 | 25083000071-dwight |
| 3 | [Nama Anggota 3] | [25083000059] | 25083000059-arjun] |
| 4 | [Nama Anggota 4] | [25083000065] | 25083000065-fiko] |
| 5 | [Nama Anggota 5] | [25083000062] | 25083000062-eman] |


Dosen Pengampu: Amadea Permana Sanusi, S.Tr.T., M.Tr.Kom

## 2. Deskripsi Sistem

Sistem Helpdesk / Tiket Layanan adalah program berbasis terminal (CLI) yang membantu staf IT support mencatat dan menangani laporan masalah dari pengguna. Sistem dapat menambah, mencari, memfilter, memperbarui status, dan menghapus tiket, serta mencatat setiap perubahan dalam riwayat, membatalkan aksi terakhir (undo), dan mengelola antrean laporan berdasarkan prioritas.

Seluruh fitur dibangun dengan Python standar tanpa library eksternal. Data disimpan di memori, sehingga hilang saat program ditutup.

| Tahap | Struktur Data | Dipakai untuk |
|-------|---------------|---------------|
| 1 | Array of Struct (list of dict) | Data tiket |
| 2 | Doubly Linked List | Riwayat penanganan |
| 3 | Stack | Undo aksi terakhir |
| 4 | Queue (tiga antrean prioritas) | Antrean laporan masuk |

## 3. Cara Menjalankan

Kebutuhan: Python 3.8 atau lebih baru. Tidak perlu `pip install` apa pun.

```bash
# 1. Clone repository
git clone https://github.com/25083000023-creator/Asd-Project-Helpdesk-Kelompok-5.git

# 2. Masuk ke folder project
cd Asd-Project-Helpdesk-Kelompok-5

# 3. Jalankan program
python main.py
```

Setelah program berjalan, pilih menu dengan mengetik angkanya lalu tekan Enter. Ketik `0` untuk keluar.

## 4. Fitur yang Sudah Ada

### Tahap 1: Manajemen Tiket (`tiket.py`)
| Menu | Kode | Fitur |
|------|------|-------|
| 1 | F1 | Tambah tiket baru dengan validasi kode, jenis masalah, dan prioritas |
| 2 | F2 | Tampilkan semua tiket beserta ringkasan per status |
| 3 | F3 | Cari tiket berdasarkan kode atau nama pelapor |
| 4 | F4 | Update status tiket (Menunggu, Diproses, Selesai) |
| 5 | F5 | Filter tiket berdasarkan jenis masalah |
| 6 | F6 | Hapus tiket (hanya yang berstatus Selesai) |

### Tahap 2: Riwayat Penanganan (`riwayat.py`)
| Menu | Kode | Fitur |
|------|------|-------|
| otomatis | R1 | Pencatatan riwayat saat tiket ditambah, diubah statusnya, atau dihapus |
| 7 | R2 | Tampilkan seluruh riwayat beserta ringkasan per aksi |
| 8 | R3 | Tampilkan riwayat per kode tiket |
| 9 | R4 | Tampilkan N riwayat terbaru |

### Tahap 3: Undo (`undo.py`)
| Menu | Kode | Fitur |
|------|------|-------|
| 10 | U3 | Batalkan satu aksi terakhir (tambah, update, hapus) menggunakan Stack |
| 11 | U5 | Lihat aksi terakhir yang bisa dibatalkan |

Aksi undo dicatat sebagai riwayat baru bertipe `UNDO`.

### Tahap 4: Antrean Laporan (`antrean.py`)
| Menu | Kode | Fitur |
|------|------|-------|
| 12 | Q2 | Laporkan masalah ke antrean (Tinggi, Sedang, atau Rendah) |
| 13 | Q3-Q4 | Catat laporan terdepan menjadi tiket (antrean Tinggi dilayani lebih dulu) |
| 14 | Q5 | Lihat isi antrean per prioritas |

## 5. Pembagian Tugas

| Nama | Tugas |
|------|-------|
| [Nama Anggota 1] | [mis. Tahap 1: F1, F2 di `tiket.py`] |
| [Nama Anggota 2] | [mis. Tahap 1: F3, F4, F5, F6 di `tiket.py`] |
| [Nama Anggota 3] | [mis. Tahap 2 dan 3: `riwayat.py`, `undo.py`] |
| [Nama Anggota 4] | [mis. Tahap 4: `antrean.py`, `main.py`, README] |

## Struktur Folder

```
|-- main.py       # Menu utama dan integrasi seluruh tahap
|-- tiket.py      # Tahap 1: data tiket (list of dict)
|-- riwayat.py    # Tahap 2: Doubly Linked List riwayat
|-- undo.py       # Tahap 3: Stack untuk undo
|-- antrean.py    # Tahap 4: Queue antrean laporan
`-- README.md     # Dokumentasi
```
