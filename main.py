import os
import time
import socket
from datetime import datetime
from network_checker import (
    cek_koneksi_socket,
    cek_ping_detail,
    label_kualitas,
    animasi_cek,
    Warna
)
from network_info import tampilkan_info_jaringan, get_hostname, get_local_ip
from monitor import mulai_monitoring


def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def animasi_boot():
    bersihkan_layar()
    langkah = [
        "Memuat modul network_checker.py",
        "Memuat modul network_info.py",
        "Memuat modul monitor.py & report.py",
        "Menyiapkan antarmuka NET-WATCH v3.0",
    ]
    print(f"\n{Warna.CYAN}{Warna.TEBAL}  [ NET-WATCH v3.0 // SYSTEM INITIALIZATION ]{Warna.RESET}\n")
    for teks in langkah:
        print(f"  {Warna.ABU}├─{Warna.RESET} {teks}...", end="", flush=True)
        time.sleep(0.22)
        print(f" {Warna.HIJAU}[OK]{Warna.RESET}")
    time.sleep(0.25)


def tampilkan_banner():
    waktu = datetime.now().strftime("%d %b %Y  •  %H:%M:%S")
    internet = cek_koneksi_socket(timeout=1.5)
    status_net = (
        f"{Warna.HIJAU}{Warna.TEBAL}● ONLINE{Warna.RESET}"
        if internet
        else f"{Warna.MERAH}{Warna.TEBAL}● OFFLINE{Warna.RESET}"
    )
    host = get_hostname()
    ip_lokal = get_local_ip()

    print(f"""{Warna.CYAN}{Warna.TEBAL}
  ███╗   ██╗███████╗████████╗   ██╗    ██╗ █████╗ ████████╗ ██████╗██╗  ██╗
  ████╗  ██║██╔════╝╚══██╔══╝   ██║    ██║██╔══██╗╚══██╔══╝██╔════╝██║  ██║
  ██╔██╗ ██║█████╗     ██║█████╗██║ █╗ ██║███████║   ██║   ██║     ███████║
  ██║╚██╗██║██╔══╝     ██║╚════╝██║███╗██║██╔══██║   ██║   ██║     ██╔══██║
  ██║ ╚████║███████╗   ██║      ╚███╔███╔╝██║  ██║   ██║   ╚██████╗██║  ██║
  ╚═╝  ╚═══╝╚══════╝   ╚═╝       ╚══╝╚══╝ ╚═╝  ╚═╝   ╚═╝    ╚═════╝╚═╝  ╚═╝{Warna.RESET}
  {Warna.ABU}Network Checker, Scanner & Monitoring Tool  •  v3.0 Ultimate  •  {waktu}{Warna.RESET}
  {Warna.CYAN}─────────────────────────────────────────────────────────────────────────{Warna.RESET}
  Status: {status_net}   {Warna.ABU}│{Warna.RESET}   Host: {Warna.PUTIH}{host}{Warna.RESET}   {Warna.ABU}│{Warna.RESET}   IP: {Warna.HIJAU}{ip_lokal}{Warna.RESET}
  {Warna.CYAN}─────────────────────────────────────────────────────────────────────────{Warna.RESET}
""")


def tampilkan_tim():
    anggota = [
        ("Ridho Budiman", "Lead, Integration, Monitoring & Report (main.py, monitor.py, report.py)"),
        ("Ilham Mukharifin Al-Zen", "Fitur 1 - Network Checker (network_checker.py)"),
        ("Muhammad Ridwan Hidayatullah", "Fitur 2 - Network Information (network_info.py)"),
    ]

    lebar_nama = max(len(nama) for nama, _ in anggota)
    lebar_peran = max(len(peran) for _, peran in anggota)
    judul = "TIM PENGEMBANG - NET-WATCH"
    lebar_kotak = max(lebar_nama + lebar_peran + 5, len(judul) + 4)
    lebar_peran = lebar_kotak - lebar_nama - 5

    print(f"{Warna.CYAN}{Warna.TEBAL}╔{'═' * lebar_kotak}╗")
    print(f"║{judul.center(lebar_kotak)}║")
    print(f"╠{'═' * lebar_kotak}╣")
    for nama, peran in anggota:
        print(
            f"║{Warna.RESET} {Warna.HIJAU}{nama:<{lebar_nama}}{Warna.RESET} : "
            f"{peran:<{lebar_peran}}{Warna.CYAN} ║"
        )
    print(f"╚{'═' * lebar_kotak}╝{Warna.RESET}")


def lihat_laporan():
    txt_file = "reports/laporan_monitoring.txt"
    print(f"{Warna.CYAN}{Warna.TEBAL}╭──────────────────────────────────────────────╮")
    print("│           RIWAYAT LAPORAN TERAKHIR           │")
    print(f"╰──────────────────────────────────────────────╯{Warna.RESET}\n")

    if not os.path.isfile(txt_file) or os.path.getsize(txt_file) == 0:
        print(f"{Warna.KUNING}[!] Belum ada laporan. Jalankan menu [3] terlebih dahulu.{Warna.RESET}")
        return

    with open(txt_file, mode="r", encoding="utf-8") as file:
        print(file.read())


def bandingkan_server():
    print(f"{Warna.CYAN}{Warna.TEBAL}╭──────────────────────────────────────────────╮")
    print("│        BANDINGKAN KECEPATAN SERVER           │")
    print(f"╰──────────────────────────────────────────────╯{Warna.RESET}\n")

    input_target = input(
        f"{Warna.CYAN}➤ Masukkan daftar target (pisah koma, Enter = default): {Warna.RESET}"
    ).strip()
    targets = (
        [t.strip() for t in input_target.split(",") if t.strip()]
        if input_target
        else ["8.8.8.8", "1.1.1.1", "google.com", "github.com"]
    )

    hasil = []
    for t in targets:
        animasi_cek(f"Mengukur ping ke {t}", durasi=0.3)
        st, lat = cek_ping_detail(t)
        hasil.append((t, st, lat))

    hasil.sort(key=lambda x: (x[1] != "ONLINE", x[2] if x[2] is not None else 99999))
    max_lat = max((lat for _, st, lat in hasil if st == "ONLINE" and lat), default=1)

    print(f"\n{Warna.TEBAL}{'NO':<4} {'TARGET':<18} {'STATUS':<11} {'LATENCY':<10} {'GRAFIK'}{Warna.RESET}")
    print(f"{Warna.ABU}{'─' * 62}{Warna.RESET}")
    for idx, (t, st, lat) in enumerate(hasil, start=1):
        if st == "ONLINE" and lat is not None:
            badge = f"{Warna.HIJAU}● ONLINE {Warna.RESET}"
            panjang_bar = max(1, int((lat / max_lat) * 16))
            warna_bar = Warna.HIJAU if lat < 50 else (Warna.KUNING if lat < 150 else Warna.MERAH)
            grafik = f"{warna_bar}{'█' * panjang_bar}{Warna.RESET}"
            lat_txt = f"{lat} ms"
        else:
            badge = f"{Warna.MERAH}● OFFLINE{Warna.RESET}"
            grafik = f"{Warna.MERAH}×{Warna.RESET}"
            lat_txt = "-"
        print(f"{idx:<4} {t:<18} {badge}  {lat_txt:<10} {grafik}")


def port_scanner_mini():
    print(f"{Warna.CYAN}{Warna.TEBAL}╭──────────────────────────────────────────────╮")
    print("│          PORT SCANNER MINI (TCP)             │")
    print(f"╰──────────────────────────────────────────────╯{Warna.RESET}\n")

    target = input(f"{Warna.CYAN}➤ IP / Hostname target (default 127.0.0.1): {Warna.RESET}").strip() or "127.0.0.1"
    ports = [
        (21, "FTP"),
        (22, "SSH"),
        (23, "Telnet"),
        (53, "DNS"),
        (80, "HTTP"),
        (443, "HTTPS"),
        (3306, "MySQL"),
        (8080, "HTTP-Alt"),
    ]

    print(f"\n{Warna.ABU}Memindai port umum pada {target}...{Warna.RESET}\n")
    print(f"{Warna.TEBAL}{'PORT':<8} {'LAYANAN':<12} {'STATUS'}{Warna.RESET}")
    print(f"{Warna.ABU}{'─' * 36}{Warna.RESET}")

    terbuka = 0
    for port, layanan in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.6)
            hasil = s.connect_ex((target, port))
            if hasil == 0:
                terbuka += 1
                status = f"{Warna.HIJAU}{Warna.TEBAL}● OPEN{Warna.RESET}"
            else:
                status = f"{Warna.ABU}○ CLOSED{Warna.RESET}"
            print(f"{port:<8} {layanan:<12} {status}")

    print(f"\n{Warna.CYAN}Selesai:{Warna.RESET} {terbuka} port terbuka dari {len(ports)} port yang dipindai.")


def menu_utama():
    animasi_boot()
    while True:
        bersihkan_layar()
        tampilkan_banner()

        lebar = 71
        daftar_menu = [
            ("[1]", "Cek Koneksi Internet & Target",     "Ping & rating kualitas (ms)",    Warna.HIJAU),
            ("[2]", "Lihat Informasi Jaringan Lokal",    "IP, hostname, FQDN & info OS",   Warna.HIJAU),
            ("[3]", "Mulai Monitoring & Simpan Laporan", "Sparkline, CSV, TXT & HTML",     Warna.HIJAU),
            ("[4]", "Bandingkan Kecepatan Server",       "Bar chart multi-target ping",    Warna.HIJAU),
            ("[5]", "Port Scanner Mini (TCP)",           "Cek port SSH, HTTP, DNS, dll",   Warna.HIJAU),
            ("[6]", "Lihat Laporan Terakhir (TXT)",      "Buka riwayat di terminal",       Warna.HIJAU),
            ("[7]", "Tim Pengembang",                    "Daftar anggota kelompok",        Warna.HIJAU),
        ]

        print(f"  {Warna.CYAN}╭{'─' * lebar}╮{Warna.RESET}")
        for kode, judul, ket, warna_kode in daftar_menu:
            isi = f"  {kode} {judul:<34} {ket:<28}"
            sisa = lebar - len(isi)
            print(
                f"  {Warna.CYAN}│{Warna.RESET}  "
                f"{Warna.TEBAL}{warna_kode}{kode}{Warna.RESET} "
                f"{judul:<34} "
                f"{Warna.ABU}{ket:<28}{Warna.RESET}"
                f"{' ' * sisa}{Warna.CYAN}│{Warna.RESET}"
            )

        print(f"  {Warna.CYAN}├{'─' * lebar}┤{Warna.RESET}")
        isi_keluar = f"  [0] {'Keluar':<34} {'Tutup aplikasi NET-WATCH':<28}"
        sisa_keluar = lebar - len(isi_keluar)
        print(
            f"  {Warna.CYAN}│{Warna.RESET}  "
            f"{Warna.MERAH}{Warna.TEBAL}[0]{Warna.RESET} "
            f"{'Keluar':<34} "
            f"{Warna.ABU}{'Tutup aplikasi NET-WATCH':<28}{Warna.RESET}"
            f"{' ' * sisa_keluar}{Warna.CYAN}│{Warna.RESET}"
        )
        print(f"  {Warna.CYAN}╰{'─' * lebar}╯{Warna.RESET}")

        pilihan = input(f"\n  {Warna.KUNING}❯ Pilih menu (0-7): {Warna.RESET}").strip()

        if pilihan == "1":
            print()
            animasi_cek("Mengecek internet global")
            internet = cek_koneksi_socket()
            status_net = f"{Warna.HIJAU}{Warna.TEBAL}[● ONLINE]{Warna.RESET}" if internet else f"{Warna.MERAH}{Warna.TEBAL}[● OFFLINE]{Warna.RESET}"
            print(f"Status Internet : {status_net}")

            target = input(f"\n{Warna.CYAN}➤ Masukkan IP / Hostname target : {Warna.RESET}").strip()
            if target:
                animasi_cek(f"Melakukan ping ke {target}")
                st, latency = cek_ping_detail(target)
                badge = f"{Warna.HIJAU}{Warna.TEBAL}[● ONLINE]{Warna.RESET}" if st == "ONLINE" else f"{Warna.MERAH}{Warna.TEBAL}[● OFFLINE]{Warna.RESET}"
                print(f"Status Target   : {badge} ({target})")
                print(f"Kualitas/Ping   : {label_kualitas(latency)}")
            else:
                print(f"{Warna.MERAH}[!] Target tidak boleh kosong.{Warna.RESET}")
            input(f"\n{Warna.ABU}Tekan Enter untuk kembali ke menu...{Warna.RESET}")

        elif pilihan == "2":
            print()
            tampilkan_info_jaringan()
            input(f"\n{Warna.ABU}Tekan Enter untuk kembali ke menu...{Warna.RESET}")

        elif pilihan == "3":
            print()
            target = input(f"{Warna.CYAN}➤ IP/Hostname target (default 8.8.8.8) : {Warna.RESET}").strip() or "8.8.8.8"
            try:
                interval = int(input(f"{Warna.CYAN}➤ Interval detik (default 5)           : {Warna.RESET}").strip() or 5)
            except ValueError:
                interval = 5
            batas_input = input(f"{Warna.CYAN}➤ Batas cek (kosong = tanpa batas)     : {Warna.RESET}").strip()
            jumlah_cek = int(batas_input) if batas_input.isdigit() else None

            mulai_monitoring(target, interval=interval, jumlah_cek=jumlah_cek)
            input(f"\n{Warna.ABU}Tekan Enter untuk kembali ke menu...{Warna.RESET}")

        elif pilihan == "4":
            print()
            bandingkan_server()
            input(f"\n{Warna.ABU}Tekan Enter untuk kembali ke menu...{Warna.RESET}")

        elif pilihan == "5":
            print()
            port_scanner_mini()
            input(f"\n{Warna.ABU}Tekan Enter untuk kembali ke menu...{Warna.RESET}")

        elif pilihan == "6":
            print()
            lihat_laporan()
            input(f"\n{Warna.ABU}Tekan Enter untuk kembali ke menu...{Warna.RESET}")

        elif pilihan == "7":
            print()
            tampilkan_tim()
            input(f"\n{Warna.ABU}Tekan Enter untuk kembali ke menu...{Warna.RESET}")

        elif pilihan == "0":
            print(f"\n  {Warna.HIJAU}Terima kasih telah menggunakan NET-WATCH v3.0!{Warna.RESET}\n")
            time.sleep(0.4)
            break

        else:
            print(f"\n  {Warna.MERAH}[!] Pilihan tidak valid. Masukkan angka 0-7.{Warna.RESET}")
            time.sleep(0.8)


if __name__ == "__main__":
    menu_utama()
