import socket
import urllib.request
import urllib.error

def cek_koneksi_internet(timeout=3):
    """
    Memeriksa apakah perangkat terhubung ke internet.
    Mengembalikan True jika ONLINE, False jika OFFLINE.
    """
    try:
        # Coba akses Google DNS (sangat andal untuk cek internet)
        urllib.request.urlopen("https://www.google.com", timeout=timeout)
        return True
    except (urllib.error.URLError, socket.timeout, OSError):
        return False


def cek_koneksi_host(host, port=80, timeout=3):
    """
    Memeriksa koneksi ke IP atau hostname tertentu.
    
    Parameter:
        host  : alamat IP (contoh: "8.8.8.8") atau hostname (contoh: "google.com")
        port  : port yang ingin dicek (default 80)
        timeout: waktu tunggu dalam detik
    
    Mengembalikan True jika bisa terhubung, False jika tidak.
    """
    try:
        # Buat socket TCP
        sock = socket.create_connection((host, port), timeout=timeout)
        sock.close()
        return True
    except (socket.timeout, socket.gaierror, ConnectionRefusedError, OSError):
        return False


def tampilkan_status(online: bool) -> str:
    """Mengubah boolean menjadi status teks."""
    return "ONLINE" if online else "OFFLINE"


# ==================== PROGRAM UTAMA ====================
if __name__ == "__main__":
    print("=" * 45)
    print("     PENGECEK KONEKSI INTERNET & HOST")
    print("=" * 45)

    # 1. Cek koneksi internet
    status_internet = cek_koneksi_internet()
    print(f"\n[1] Status Koneksi Internet : {tampilkan_status(status_internet)}")

    # 2. Cek ke beberapa host / IP
    daftar_host = [
        ("8.8.8.8", 53),          # Google DNS
        ("1.1.1.1", 53),          # Cloudflare DNS
        ("google.com", 80),
        ("github.com", 443),
        ("192.168.1.1", 80),      # Biasanya router lokal
    ]

    print("\n[2] Status Koneksi ke Host/IP:")
    print("-" * 45)
    for host, port in daftar_host:
        status = cek_koneksi_host(host, port)
        print(f"  {host:<20} → {tampilkan_status(status)}")

    print("\n" + "=" * 45)