from network_checker import cek_koneksi_socket, cek_status_target
from network_info import tampilkan_info_jaringan
from monitor import mulai_monitoring


def menu_utama():
    while True:
        print("\n=== NET-WATCH: NETWORK MONITORING TOOL ===")
        print("1. Cek Koneksi Internet & Target (Network Checker)")
        print("2. Lihat Informasi Jaringan Lokal (Network Info)")
        print("3. Mulai Monitoring Jaringan & Simpan Laporan")
        print("0. Keluar")

        pilihan = input("Pilih menu (0-3): ").strip()

        if pilihan == "1":
            print("\n=== NETWORK CHECKER ===")
            status_internet = "ONLINE" if cek_koneksi_socket() else "OFFLINE"
            print(f"Status Koneksi Internet : {status_internet}")

            target = input("Masukkan IP atau hostname (contoh: google.com / 8.8.8.8): ").strip()
            if target:
                status_target = cek_status_target(target)
                print(f"Status Target ({target}) : {status_target}")
            else:
                print("Target tidak boleh kosong.")

        elif pilihan == "2":
            print()
            tampilkan_info_jaringan()

        elif pilihan == "3":
            print("\n=== NETWORK MONITORING ===")
            target = input("Masukkan IP/hostname yang dimonitor (default: 8.8.8.8): ").strip() or "8.8.8.8"

            try:
                interval = int(input("Interval pengecekan dalam detik (default: 5): ").strip() or 5)
            except ValueError:
                interval = 5

            batas_input = input("Jumlah pengecekan (kosongkan untuk tanpa batas): ").strip()
            jumlah_cek = int(batas_input) if batas_input.isdigit() else None

            mulai_monitoring(target, interval=interval, jumlah_cek=jumlah_cek)

        elif pilihan == "0":
            print("Keluar dari program. Sampai jumpa!")
            break

        else:
            print("Pilihan tidak valid, silakan masukkan angka 0-3.")


if __name__ == "__main__":
    menu_utama()
