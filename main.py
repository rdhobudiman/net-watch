"""Menu utama Network Toolkit"""
import monitor
import network_checker
import network_info
import report

MENU = {
    "1": ("Network Checker", network_checker.menu),
    "2": ("Informasi Jaringan", network_info.tampilkan_info),
    "3": ("Monitoring Jaringan", monitor.menu),
    "4": ("Lihat & Simpan Laporan", report.buat_laporan),
}


def main():
    while True:
        print("\n===== NETWORK TOOLKIT =====")
        for nomor, (nama, _) in MENU.items():
            print(f"{nomor}. {nama}")
        print("0. Keluar")
        pilih = input("Pilih menu: ").strip()
        if pilih == "0":
            break
        if pilih in MENU:
            MENU[pilih][1]()
        else:
            print("Pilihan tidak valid.")
    print("Sampai jumpa!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nSampai jumpa!")