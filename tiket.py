"""Tahap 1 - pengelolaan data tiket menggunakan list of dict."""
from datetime import datetime

DAFTAR_TIKET = []
JENIS_MASALAH = ["Hardware", "Software", "Jaringan", "Akun", "Lainnya"]
STATUS_TIKET = ["Menunggu", "Diproses", "Selesai"]
PRIORITAS = ["Tinggi", "Sedang", "Rendah"]
_counter = 1

def validasi_teks(teks, label, minimum=2):
    teks = str(teks).strip()
    if len(teks) < minimum:
        raise ValueError(f"{label} minimal {minimum} karakter.")
    return teks

def validasi_jenis(jenis):
    for item in JENIS_MASALAH:
        if item.lower() == str(jenis).strip().lower():
            return item
    raise ValueError("Jenis masalah harus: " + ", ".join(JENIS_MASALAH))

def validasi_prioritas(prioritas):
    for item in PRIORITAS:
        if item.lower() == str(prioritas).strip().lower():
            return item
    raise ValueError("Prioritas harus: " + ", ".join(PRIORITAS))

def validasi_status(status):
    for item in STATUS_TIKET:
        if item.lower() == str(status).strip().lower():
            return item
    raise ValueError("Status harus: " + ", ".join(STATUS_TIKET))

def buat_tiket(nama, jenis, deskripsi, prioritas="Sedang", kode=None):
    """Fungsi inti pembuat tiket; dipakai F1 dan Q3."""
    global _counter
    nama = validasi_teks(nama, "Nama pelapor")
    jenis = validasi_jenis(jenis)
    deskripsi = validasi_teks(deskripsi, "Deskripsi", 5)
    prioritas = validasi_prioritas(prioritas)
    if kode is None or not str(kode).strip():
        kode = f"TKT{_counter:03d}"
    kode = str(kode).strip().upper()
    if any(t["kode"] == kode for t in DAFTAR_TIKET):
        raise ValueError("Kode tiket sudah digunakan.")
    tiket = {"kode": kode, "nama_pelapor": nama, "jenis_masalah": jenis,
             "deskripsi": deskripsi, "prioritas": prioritas,
             "status": "Menunggu", "waktu_dibuat": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    DAFTAR_TIKET.append(tiket)
    _counter = max(_counter + 1, int(kode[3:]) + 1 if kode.startswith("TKT") and kode[3:].isdigit() else _counter + 1)
    return tiket

def hapus_tiket_data(kode):
    for i, t in enumerate(DAFTAR_TIKET):
        if t["kode"] == str(kode).strip().upper():
            return DAFTAR_TIKET.pop(i)
    return None

def tambah_tiket():
    try:
        nama=input("Nama pelapor: "); jenis=input("Jenis masalah (Hardware/Software/Jaringan/Akun/Lainnya): ")
        deskripsi=input("Deskripsi: "); prioritas=input("Prioritas (Tinggi/Sedang/Rendah): ")
        t=buat_tiket(nama,jenis,deskripsi,prioritas)
        print(f"Berhasil menambahkan tiket {t['kode']}.")
    except ValueError as e: print("Input ditolak:", e)

def tampilkan_semua_tiket():
    tampilkan_tabel(DAFTAR_TIKET)

def tampilkan_tabel(data):
    if not data: print("Belum ada tiket."); return
    print("-"*112)
    print(f"{'KODE':10} | {'PELAPOR':18} | {'JENIS':12} | {'PRIORITAS':9} | {'STATUS':10} | DESKRIPSI")
    print("-"*112)
    for t in data:
        print(f"{t['kode']:10} | {t['nama_pelapor'][:18]:18} | {t['jenis_masalah']:12} | {t['prioritas']:9} | {t['status']:10} | {t['deskripsi']}")
    print("-"*112)

def cari_tiket():
    kode=input("Masukkan kode tiket: ").strip().upper()
    t=next((x for x in DAFTAR_TIKET if x["kode"]==kode),None)
    if t: tampilkan_tabel([t])
    else: print("Tiket tidak ditemukan.")

def update_status():
    kode=input("Kode tiket: ").strip().upper()
    t=next((x for x in DAFTAR_TIKET if x["kode"]==kode),None)
    if not t: print("Tiket tidak ditemukan."); return
    try:
        status=validasi_status(input("Status baru (Menunggu/Diproses/Selesai): "))
        t["status"]=status; print("Status berhasil diperbarui.")
    except ValueError as e: print("Input ditolak:",e)

def filter_jenis_masalah():
    try: jenis=validasi_jenis(input("Jenis masalah: "))
    except ValueError as e: print("Input ditolak:",e); return
    tampilkan_tabel([t for t in DAFTAR_TIKET if t["jenis_masalah"]==jenis])

def hapus_tiket():
    kode=input("Kode tiket yang akan dihapus: ").strip().upper()
    t=next((x for x in DAFTAR_TIKET if x["kode"]==kode),None)
    if not t: print("Tiket tidak ditemukan."); return
    if t["status"]!="Selesai": print("Hanya tiket berstatus Selesai yang dapat dihapus."); return
    if input("Yakin hapus? (y/n): ").strip().lower()=="y":
        hapus_tiket_data(kode); print("Tiket berhasil dihapus.")
    else: print("Penghapusan dibatalkan.")
