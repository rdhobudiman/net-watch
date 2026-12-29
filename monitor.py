"""Fitur 3 - Network Monitoring"""
import csv
import os
import time
from datetime import datetime

from network_checker import cek_host, status

FILE_RIWAYAT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "reports","monitoring_history.csv")


def simpan(waktu, host, hasil):
    baru = not os.path.exists(FILE_RIWAYAT) or os.path.getsize(FILE_RIWAYAT) == 0
    with open(FILE_RIWAYAT, "a", newline="", encoding="utf-8") as f:
        penulis = csv.writer(f)
        if baru:
            penulis.writerow(["waktu", "host", "status"])
        penulis.writerow([waktu, host, hasil])


def monitor(host, jeda=5, jumlah=0):
    """jumlah = 0 berarti terus berjalan sampai Ctrl+C."""
    berhasil = gagal = 0
    print(f"\nMemantau {host}. Tekan Ctrl+C untuk berhenti.")
    try:
        while True:
            ok = cek_host(host)
            waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            berhasil += ok
            gagal += not ok
            simpan(waktu, host, status(ok))
            print(f"[{waktu}] {status(ok):7} | berhasil: {berhasil} | gagal: {gagal}")
            if jumlah and berhasil + gagal >= jumlah:
                break
            time.sleep(jeda)
    except KeyboardInterrupt:
        print("\nMonitoring dihentikan.")
    print(f"Total: {berhasil + gagal}, berhasil: {berhasil}, gagal: {gagal}")


def minta_angka(pesan, bawaan, minimal):
    while True:
        teks = input(f"{pesan} [{bawaan}]: ").strip()
        if not teks:
            return bawaan
        if teks.isdecimal() and int(teks) >= minimal:
            return int(teks)
        print(f"Masukkan angka minimal {minimal}.")


def menu():
    host = input("Host yang dipantau [google.com]: ").strip() or "google.com"
    jeda = minta_angka("Jeda antar pengecekan (detik)", 5, 1)
    jumlah = minta_angka("Jumlah pengecekan (0 = terus menerus)", 10, 0)
    monitor(host, jeda, jumlah)


if __name__ == "__main__":
    try:
        menu()
    except (KeyboardInterrupt, EOFError):
        print("\nSelesai.")