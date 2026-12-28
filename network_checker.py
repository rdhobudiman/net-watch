import socket
import subprocess
import platform


def cek_koneksi_socket(host="8.8.8.8", port=53, timeout=3):
    """
    Memeriksa koneksi internet/host menggunakan socket.
    Default mengecek DNS Google (8.8.8.8 port 53).
    """
    try:
        socket.setdefaulttimeout(timeout)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
        return True
    except socket.error:
        return False


def cek_ping(target, timeout=2):
    """
    Memeriksa koneksi ke IP atau hostname tertentu menggunakan perintah ping sistem.
    """
    param = "-n" if platform.system().lower() == "windows" else "-c"
    timeout_param = "-w" if platform.system().lower() == "windows" else "-W"
    timeout_val = str(timeout * 1000) if platform.system().lower() == "windows" else str(timeout)

    command = ["ping", param, "1", timeout_param, timeout_val, target]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return result.returncode == 0
    except Exception:
        return False


def cek_status_target(target):
    """Mengembalikan string 'ONLINE' atau 'OFFLINE' untuk target tertentu."""
    return "ONLINE" if cek_ping(target) else "OFFLINE"


if __name__ == "__main__":
    print("=== NETWORK CHECKER ===")
    status_internet = "ONLINE" if cek_koneksi_socket() else "OFFLINE"
    print(f"Status Koneksi Internet : {status_internet}")

    target = input("Masukkan IP atau hostname (contoh: google.com / 8.8.8.8): ").strip()
    if target:
        status_target = cek_status_target(target)
        print(f"Status Target ({target}) : {status_target}")
    else:
        print("Target tidak boleh kosong.")