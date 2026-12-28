import os
import time
from datetime import datetime
from network_checker import cek_status_target
from report import simpan_ke_csv, simpan_ringkasan_txt


def mulai_monitoring(
    target,
    interval=5,
    jumlah_cek=None,
    csv_file="reports/monitoring_history.csv",
    txt_file="reports/laporan_monitoring.txt"
):
    """Melakukan monitoring jaringan secara berkala dan menyimpan laporan."""
    os.makedirs("reports", exist_ok=True)

    sukses = 0
    gagal = 0
    total = 0
    riwayat_txt = []

    print(f"\nMemulai monitoring ke '{target}' setiap {interval} detik...")
    if jumlah_cek is None:
        print("Tekan Ctrl+C untuk berhenti dan menyimpan laporan.\n")
    else:
        print(f"Akan berjalan sebanyak {jumlah_cek} kali pengecekan.\n")

    try:
        while True:
            total += 1
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            status = cek_status_target(target)

            if status == "ONLINE":
                sukses += 1
            else:
                gagal += 1

            log_line = (
                f"[{timestamp}] Target: {target} | Status: {status} "
                f"| Sukses: {sukses} | Gagal: {gagal}"
            )
            print(log_line)
            riwayat_txt.append(log_line)

            simpan_ke_csv(csv_file, [timestamp, target, status, sukses, gagal])

            if jumlah_cek is not None and total >= jumlah_cek:
                break

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitoring dihentikan oleh pengguna.")

    finally:
        simpan_ringkasan_txt(txt_file, target, total, sukses, gagal, riwayat_txt)
        print("\n=== RINGKASAN MONITORING ===")
        print(f"Total Cek : {total}")
        print(f"Berhasil  : {sukses}")
        print(f"Gagal     : {gagal}")
        print(f"File CSV  : {csv_file}")
        print(f"File TXT  : {txt_file}")


if __name__ == "__main__":
    print("=== NETWORK MONITORING ===")
    target = input("Masukkan IP/hostname yang dimonitor (default: 8.8.8.8): ").strip() or "8.8.8.8"

    try:
        interval = int(input("Interval pengecekan dalam detik (default: 5): ").strip() or 5)
    except ValueError:
        interval = 5

    batas_input = input("Jumlah pengecekan (kosongkan untuk tanpa batas): ").strip()
    jumlah_cek = int(batas_input) if batas_input.isdigit() else None

    mulai_monitoring(target, interval=interval, jumlah_cek=jumlah_cek)
