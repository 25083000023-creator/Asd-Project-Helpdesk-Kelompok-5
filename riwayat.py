"""Tahap 2 - Doubly Linked List untuk riwayat aktivitas yang bersifat append-only."""
from datetime import datetime

class Node:
    def __init__(self, data):
        self.data=data; self.prev=None; self.next=None

class Riwayat:
    def __init__(self):
        self.head=None; self.tail=None; self.jumlah=0; self.no_urut=1
    def tambah(self, aksi, kode_tiket, nilai_lama="-", nilai_baru="-", aksi_dibatalkan="-"):
        data={"no_urut":self.no_urut,"waktu":datetime.now().strftime("%H:%M:%S"),
              "aksi":aksi,"kode_tiket":kode_tiket,"nilai_lama":nilai_lama,
              "nilai_baru":nilai_baru,"aksi_dibatalkan":aksi_dibatalkan}
        node=Node(data)
        if self.tail is None: self.head=self.tail=node
        else:
            node.prev=self.tail; self.tail.next=node; self.tail=node
        self.no_urut+=1; self.jumlah+=1
        return data
    def semua(self):
        hasil=[]; cur=self.head
        while cur: hasil.append(cur.data); cur=cur.next
        return hasil
    def cari(self, kode):
        return [x for x in self.semua() if x["kode_tiket"].upper()==kode.upper()]
    def terbaru(self, n):
        return self.semua()[-n:] if n>0 else []
    def ringkasan(self):
        hasil={}
        for x in self.semua(): hasil[x["aksi"]]=hasil.get(x["aksi"],0)+1
        return hasil

RIWAYAT=Riwayat()

def catat_riwayat(aksi,kode_tiket,nilai_lama="-",nilai_baru="-",aksi_dibatalkan="-"):
    return RIWAYAT.tambah(aksi,kode_tiket,nilai_lama,nilai_baru,aksi_dibatalkan)

def cetak(data):
    if not data: print("Riwayat tidak ditemukan."); return
    print(f"{'NO':4} {'WAKTU':10} {'AKSI':20} {'KODE':10} {'LAMA':22} {'BARU':25}")
    for x in data:
        print(f"{x['no_urut']:<4} {x['waktu']:10} {x['aksi']:20} {x['kode_tiket']:10} {x['nilai_lama'][:22]:22} {x['nilai_baru'][:25]:25}")

def tampilkan_semua_riwayat():
    cetak(RIWAYAT.semua())
    print("Ringkasan per aksi:", RIWAYAT.ringkasan())

def tampilkan_riwayat_tiket(kode):
    cetak(RIWAYAT.cari(kode))

def tampilkan_riwayat_terbaru(n):
    if not isinstance(n,int) or n<1: print("N harus bilangan bulat positif."); return
    cetak(RIWAYAT.terbaru(n))
