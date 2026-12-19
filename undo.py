"""Tahap 3 - Stack LIFO untuk membatalkan aksi terakhir."""
from copy import deepcopy
from tiket import DAFTAR_TIKET
from riwayat import catat_riwayat

class Stack:
    def __init__(self): self._data=[]
    def push(self,item): self._data.append(item)
    def pop(self): return self._data.pop() if self._data else None
    def peek(self): return self._data[-1] if self._data else None
    def is_empty(self): return len(self._data)==0
    def size(self): return len(self._data)
    def clear(self): self._data.clear()

UNDO=Stack()

def rekam_aksi(jenis,kode,sebelum=None,sesudah=None):
    UNDO.push({"jenis":jenis,"kode":kode,"sebelum":deepcopy(sebelum),"sesudah":deepcopy(sesudah)})

def lihat_aksi_terakhir():
    a=UNDO.peek()
    if not a: print("Tidak ada aksi yang bisa dibatalkan.")
    else: print("Aksi terakhir:",a["jenis"],"|",a["kode"])

def undo_satu():
    a=UNDO.pop()
    if not a: print("Tidak ada aksi yang bisa dibatalkan."); return
    kode=a["kode"]; jenis=a["jenis"]
    if jenis=="TAMBAH":
        DAFTAR_TIKET[:] = [t for t in DAFTAR_TIKET if t["kode"]!=kode]
    elif jenis=="UPDATE":
        t=next((x for x in DAFTAR_TIKET if x["kode"]==kode),None)
        if t and a["sebelum"]: t.update(a["sebelum"])
    elif jenis=="HAPUS":
        if a["sebelum"] and not any(t["kode"]==kode for t in DAFTAR_TIKET):
            DAFTAR_TIKET.append(deepcopy(a["sebelum"]))
    catat_riwayat("UNDO",kode,jenis,"Dibatalkan",jenis)
    print(f"Undo berhasil: {jenis} pada {kode}.")
