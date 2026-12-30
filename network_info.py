import socket
import platform
from network_checker import Warna


def get_hostname():
    return socket.gethostname()


def get_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"


def tampilkan_info_jaringan():
    hostname = get_hostname()
    fqdn = socket.getfqdn()
    local_ip = get_local_ip()
    os_info = f"{platform.system()} {platform.release()}"

    data = [
        ("Hostname", hostname),
        ("FQDN", fqdn),
        ("IP Lokal", local_ip),
        ("Sistem Operasi", os_info),
        ("Arsitektur", platform.machine()),
        ("Versi Python", platform.python_version()),
    ]

    lebar_kunci = max(len(k) for k, _ in data)
    lebar_nilai = max(len(v) for _, v in data)
    judul = "INFORMASI JARINGAN LOKAL"
    lebar_kotak = max(lebar_kunci + lebar_nilai + 5, len(judul) + 6)
    lebar_nilai = lebar_kotak - lebar_kunci - 5

    print(f"{Warna.CYAN}{Warna.TEBAL}╔{'═' * lebar_kotak}╗")
    print(f"║{judul.center(lebar_kotak)}║")
    print(f"╠{'═' * lebar_kotak}╣")
    for kunci, nilai in data:
        print(
            f"║{Warna.RESET} {Warna.HIJAU}{kunci:<{lebar_kunci}}{Warna.RESET} : "
            f"{nilai:<{lebar_nilai}}{Warna.CYAN} ║"
        )
    print(f"╚{'═' * lebar_kotak}╝{Warna.RESET}")
