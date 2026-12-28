import csv
import os
from datetime import datetime


def simpan_ke_csv(filename, data_row):
    """
    Menyimpan satu baris hasil monitoring ke file CSV.
    data_row: [timestamp, target, status, total_sukses, total_gagal]
    """
    folder = os.path.dirname(filename)
    if folder:
        os.makedirs(folder, exist_ok=True)

    file_exists = os.path.isfile(filename)

    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Timestamp", "Target", "Status", "Total Sukses", "Total Gagal"])
        writer.writerow(data_row)


def simpan_ringkasan_txt(filename, target, total_cek, sukses, gagal, riwayat):
    """Menyimpan ringkasan dan riwayat monitoring ke file TXT."""
    folder = os.path.dirname(filename)
    if folder:
        os.makedirs(folder, exist_ok=True)

    waktu_simpan = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    persentase_sukses = (sukses / total_cek * 100) if total_cek > 0 else 0

    with open(filename, mode="w", encoding="utf-8") as file:
        file.write("=== LAPORAN MONITORING JARINGAN ===\n")
        file.write(f"Waktu Laporan        : {waktu_simpan}\n")
        file.write(f"Target               : {target}\n")
        file.write(f"Total Pengecekan     : {total_cek}\n")
        file.write(f"Koneksi Berhasil     : {sukses}\n")
        file.write(f"Koneksi Gagal        : {gagal}\n")
        file.write(f"Tingkat Keberhasilan : {persentase_sukses:.2f}%\n")
        file.write("\n--- Riwayat Pengecekan ---\n")
        for baris in riwayat:
            file.write(baris + "\n")
            