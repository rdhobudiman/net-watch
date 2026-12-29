"""Fitur 3 - Report"""
import csv
import os

from monitor import FILE_RIWAYAT

FILE_LAPORAN = os.path.join(os.path.dirname(FILE_RIWAYAT), "laporan.txt")


def buat_laporan():
    if not os.path.exists(FILE_RIWAYAT):
        print("Belum ada riwayat. Jalankan monitoring dulu.")
        return
    with open(FILE_RIWAYAT, newline="", encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    if not data:
        print("Riwayat masih kosong.")
        return

    rekap = {}
    for baris in data:
        hitung = rekap.setdefault(baris["host"], [0, 0])
        hitung[0 if baris["status"] == "ONLINE" else 1] += 1

    teks = ["=== LAPORAN MONITORING JARINGAN ==="]
    for host, (ok, gagal) in rekap.items():
        persen = ok / (ok + gagal) * 100
        teks.append(f"{host}: berhasil {ok}, gagal {gagal}, "
                    f"keberhasilan {persen:.1f}%")
    teks.append("\n10 riwayat terakhir:")
    teks += [f"{b['waktu']}  {b['host']}  {b['status']}" for b in data[-10:]]

    isi = "\n".join(teks)
    print("\n" + isi)
    with open(FILE_LAPORAN, "w", encoding="utf-8") as f:
        f.write(isi + "\n")
    print("\nLaporan disimpan ke:", FILE_LAPORAN)


if __name__ == "__main__":
    buat_laporan()