"""Fitur 2 - Network Information"""
import platform
import socket
import subprocess
import uuid


def ip_lokal():
    try:
        # connect() pada UDP tidak mengirim data, hanya memilih antarmuka
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return "Tidak terhubung"


def nama_perangkat():
    return socket.gethostname()


def gateway():
    sistem = platform.system()
    perintah = {
        "Windows": ["route", "print", "-4", "0.0.0.0"],
        "Darwin": ["route", "-n", "get", "default"],
    }.get(sistem, ["ip", "route", "show", "default"])
    try:
        keluaran = subprocess.run(perintah, capture_output=True, text=True,
                                  errors="ignore", timeout=5).stdout
    except (OSError, subprocess.TimeoutExpired):
        return "Tidak diketahui"
    for baris in keluaran.splitlines():
        kata = baris.split()
        if sistem == "Windows" and kata[:2] == ["0.0.0.0", "0.0.0.0"]:
            return kata[2]
        if sistem == "Darwin" and kata[:1] == ["gateway:"]:
            return kata[1]
        if kata[:2] == ["default", "via"]:
            return kata[2]
    return "Tidak diketahui"


def alamat_mac():
    angka = f"{uuid.getnode():012X}"
    return ":".join(angka[i:i + 2] for i in range(0, 12, 2))


def tampilkan_info():
    print("\n--- INFORMASI JARINGAN ---")
    print("Nama perangkat :", nama_perangkat())
    print("IP lokal       :", ip_lokal())
    print("Gateway        :", gateway())
    print("Alamat MAC     :", alamat_mac())
    print("Sistem operasi :", platform.system(), platform.release())


if __name__ == "__main__":
    tampilkan_info()