import socket
import platform


def get_hostname():
    """Mengambil nama perangkat (hostname)."""
    return socket.gethostname()


def get_local_ip():
    """
    Mengambil alamat IP lokal utama yang terhubung ke jaringan.
    """
    try:
        # Membuat socket UDP tanpa benar-benar mengirim data
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        # Fallback jika tidak ada koneksi keluar
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "127.0.0.1"


def get_all_ips(hostname):
    """Mengambil daftar alamat IP yang terasosiasi dengan hostname."""
    try:
        _, _, ip_list = socket.gethostbyname_ex(hostname)
        return ip_list
    except Exception:
        return []


def tampilkan_info_jaringan():
    hostname = get_hostname()
    local_ip = get_local_ip()
    all_ips = get_all_ips(hostname)
    os_info = f"{platform.system()} {platform.release()}"
    fqdn = socket.getfqdn()

    print("=== NETWORK INFORMATION ===")
    print(f"Hostname / Nama Perangkat : {hostname}")
    print(f"FQDN                      : {fqdn}")
    print(f"Alamat IP Lokal Utama     : {local_ip}")
    print(f"Daftar IP Terdeteksi      : {', '.join(all_ips) if all_ips else '-'}")
    print(f"Sistem Operasi            : {os_info}")


if __name__ == "__main__":
    tampilkan_info_jaringan()