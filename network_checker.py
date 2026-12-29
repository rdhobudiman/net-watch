"""Fitur 1 - Network Checker"""
import platform
import socket
import subprocess


def cek_internet(timeout=3):
    """ONLINE jika salah satu server DNS publik bisa dihubungi."""
    for server in ("1.1.1.1", "8.8.8.8"):
        try:
            with socket.create_connection((server, 53), timeout=timeout):
                return True
        except OSError:
            pass
    return False


def ping(host, timeout=2):
    sistem = platform.system()
    if sistem == "Windows":
        perintah = ["ping", "-n", "1", "-w", str(timeout * 1000)]
        if ":" not in host:
            perintah.append("-4")
    elif sistem == "Darwin":
        perintah = ["ping", "-c", "1", "-W", str(timeout * 1000)]
    else:
        perintah = ["ping", "-c", "1", "-W", str(timeout)]
    try:
        hasil = subprocess.run(perintah + [host], capture_output=True,
                               text=True, errors="ignore", timeout=timeout + 5)
    except (OSError, subprocess.TimeoutExpired):
        return False
    if hasil.returncode != 0:
        return False
    # Windows bisa sukses walau "Destination host unreachable"
    if sistem == "Windows" and ":" not in host:
        return "TTL=" in hasil.stdout.upper()
    return True


def cek_host(host):
    """Coba ping; jika gagal (ping sering diblokir), coba port 443 dan 80."""
    host = host.strip()
    if not host or host.startswith("-") or " " in host:
        return False
    if ping(host):
        return True
    for port in (443, 80):
        try:
            with socket.create_connection((host, port), timeout=2):
                return True
        except (OSError, UnicodeError):
            pass
    return False


def status(berhasil):
    return "ONLINE" if berhasil else "OFFLINE"


def menu():
    while True:
        print("\n--- NETWORK CHECKER ---")
        print("1. Cek koneksi internet")
        print("2. Cek IP / hostname")
        print("0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            print("Status internet:", status(cek_internet()))
        elif pilih == "2":
            host = input("Masukkan IP/hostname: ").strip()
            if host:
                print(f"{host}: {status(cek_host(host))}")
        elif pilih == "0":
            return
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    try:
        menu()
    except (KeyboardInterrupt, EOFError):
        print("\nSelesai.")