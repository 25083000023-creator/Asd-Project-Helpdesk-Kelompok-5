"""Tahap 4 - Queue FIFO buatan sendiri untuk tiga prioritas."""
from collections import deque
from tiket import validasi_teks, validasi_jenis, validasi_prioritas, buat_tiket, DAFTAR_TIKET
from riwayat import catat_riwayat
from undo import UNDO

class Queue:
    def __init__(self): self._data=deque()
    def enqueue(self,item): self._data.append(item)
    def dequeue(self): return self._data.popleft() if self._data else None
    def front(self): return self._data[0] if self._data else None
    def is_empty(self): return len(self._data)==0
    def size(self): return len(self._data)
    def to_list(self): return list(self._data)

ANTREAN={"Tinggi":Queue(),"Sedang":Queue(),"Rendah":Queue()}
_no_laporan_berikutnya=1
def prioritas_berikutnya():
    for p in ("Tinggi","Sedang","Rendah"):
        if not ANTREAN[p].is_empty(): return p
    return None

def laporkan_masalah():
    global _no_laporan_berikutnya
    try:
        nama=validasi_teks(input("Nama pelapor: "),"Nama pelapor")
        jenis=validasi_jenis(input("Jenis masalah: "))
        deskripsi=validasi_teks(input("Deskripsi: "),"Deskripsi",5)
        prioritas=validasi_prioritas(input("Prioritas (Tinggi/Sedang/Rendah): "))
        nomor=_no_laporan_berikutnya
        item={"no_laporan":nomor,"nama_pelapor":nama,"jenis_masalah":jenis,
              "deskripsi":deskripsi,"prioritas":prioritas}
        ANTREAN[prioritas].enqueue(item)
        _no_laporan_berikutnya+=1
        print(f"Laporan berhasil masuk antrean {prioritas}.")
    except ValueError as e: print("Input ditolak:",e)

def catat_laporan_berikutnya():
    p=prioritas_berikutnya()
    if p is None: print("Tidak ada laporan dalam antrean."); return
    item=ANTREAN[p].front()
    print(f"Laporan berikutnya: {item['nama_pelapor']} | {item['jenis_masalah']} | {p}")
    pilihan=input("Catat menjadi tiket? (y/t/n): ").strip().lower()
    if pilihan=="n": print("Laporan tetap berada dalam antrean."); return
    if pilihan=="t":
        ANTREAN[p].dequeue(); print("Laporan terdepan dibatalkan."); return
    if pilihan!="y": print("Pilihan tidak valid; laporan tetap dalam antrean."); return
    kode=input("Kode tiket baru: ").strip().upper()
    if not kode: print("Kode tidak boleh kosong; laporan tetap dalam antrean."); return
    if any(t["kode"]==kode for t in DAFTAR_TIKET):
        print("Kode tiket sudah digunakan; laporan tetap dalam antrean."); return
    # Semua validasi sebelum dequeue agar laporan tidak hilang jika gagal.
    try:
        tiket=buat_tiket(item["nama_pelapor"],item["jenis_masalah"],item["deskripsi"],p,kode)
    except ValueError as e:
        print("Gagal membuat tiket:",e); return
    ANTREAN[p].dequeue()
    ringkasan=f"{tiket['jenis_masalah']}; {tiket['prioritas']}"
    catat_riwayat("TAMBAH_ANTREAN",kode,"-",ringkasan)
    UNDO.clear()
    print(f"Laporan dari {item['nama_pelapor']} dicatat sebagai tiket {kode} berstatus {tiket['status']}.")
    print("Stack Undo dikosongkan.")
def lihat_antrean():
    ada=False
    for p in ("Tinggi","Sedang","Rendah"):
        items=ANTREAN[p].to_list()
        print(f"\\nPrioritas {p} ({len(items)} laporan):")
        if not items: print("  Kosong")
        for x in items:
            ada=True; print(f"  #{x['no_laporan']} {x['nama_pelapor']} | {x['jenis_masalah']} | {x['deskripsi']}")
    if not ada: print("Semua antrean kosong.")
