from tiket import (tambah_tiket,tampilkan_semua_tiket,cari_tiket,update_status,
                   filter_jenis_masalah,hapus_tiket,DAFTAR_TIKET,hapus_tiket_data)
from riwayat import (catat_riwayat,tampilkan_semua_riwayat,tampilkan_riwayat_tiket,
                     tampilkan_riwayat_terbaru)
from undo import rekam_aksi,undo_satu,lihat_aksi_terakhir,UNDO
from antrean import laporkan_masalah,catat_laporan_berikutnya,lihat_antrean

def menu():
    while True:
        print("""
========== SISTEM HELPDESK ==========
1. Tambah tiket (F1)
2. Tampilkan semua tiket (F2)
3. Cari tiket (F3)
4. Update status (F4)
5. Filter jenis masalah (F5)
6. Hapus tiket selesai (F6)
7. Tampilkan seluruh riwayat (R2)
8. Cari riwayat tiket (R3)
9. Tampilkan N riwayat terbaru (R4)
10. Undo satu aksi (U3)
11. Lihat aksi terakhir (U5)
12. Laporkan masalah ke antrean (Q2)
13. Catat laporan berikutnya menjadi tiket (Q3-Q4)
14. Lihat antrean (Q5)
0. Keluar
""")
        p=input("Pilih menu: ").strip()
        if p=="1":
            sebelum={t["kode"] for t in DAFTAR_TIKET}; tambah_tiket()
            baru=next((t for t in DAFTAR_TIKET if t["kode"] not in sebelum),None)
            if baru:
                rekam_aksi("TAMBAH",baru["kode"],None,baru.copy())
                catat_riwayat("TAMBAH",baru["kode"],"-",f"{baru['jenis_masalah']}; {baru['prioritas']}")
        elif p=="2": tampilkan_semua_tiket()
        elif p=="3": cari_tiket()
        elif p=="4":
            kode=input("Kode tiket: ").strip().upper(); t=next((x for x in DAFTAR_TIKET if x["kode"]==kode),None)
            if not t: print("Tiket tidak ditemukan."); continue
            lama=t.copy(); from tiket import validasi_status
            try:
                baru=validasi_status(input("Status baru: ")); t["status"]=baru
                rekam_aksi("UPDATE",kode,lama,t.copy()); catat_riwayat("UPDATE",kode,lama["status"],baru)
                print("Status diperbarui.")
            except ValueError as e: print(e)
        elif p=="5": filter_jenis_masalah()
        elif p=="6":
            kode=input("Kode tiket: ").strip().upper(); t=next((x for x in DAFTAR_TIKET if x["kode"]==kode),None)
            if not t: print("Tiket tidak ditemukan."); continue
            if t["status"]!="Selesai": print("Hanya tiket Selesai yang dapat dihapus."); continue
            if input("Yakin hapus? (y/n): ").lower()=="y":
                lama=t.copy(); hapus_tiket_data(kode); rekam_aksi("HAPUS",kode,lama,None)
                catat_riwayat("HAPUS",kode,lama["status"],"-"); print("Tiket dihapus.")
        elif p=="7": tampilkan_semua_riwayat()
        elif p=="8": tampilkan_riwayat_tiket(input("Kode tiket: ").strip().upper())
        elif p=="9":
            try: tampilkan_riwayat_terbaru(int(input("Jumlah N: ")))
            except ValueError: print("N harus berupa bilangan bulat.")
        elif p=="10": undo_satu()
        elif p=="11": lihat_aksi_terakhir()
        elif p=="12": laporkan_masalah()
        elif p=="13": catat_laporan_berikutnya()
        elif p=="14": lihat_antrean()
        elif p=="0": print("Terima kasih."); break
        else: print("Pilihan tidak valid.")

if __name__=="__main__": menu()
