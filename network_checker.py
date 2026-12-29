import socket
import subprocess
import platform
import re
import time


class Warna:
    CYAN = "\033[96m"
    BIRU = "\033[94m"
    HIJAU = "\033[92m"
    MERAH = "\033[91m"
    KUNING = "\033[93m"
    ABU = "\033[90m"
    PUTIH = "\033[97m"
    TEBAL = "\033[1m"
    RESET = "\033[0m"


def animasi_cek(pesan="Memeriksa koneksi", durasi=0.8):
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    akhir = time.time() + durasi
    i = 0
    while time.time() < akhir:
        frame = frames[i % len(frames)]
        print(f"\r{Warna.CYAN}{frame}{Warna.RESET} {Warna.KUNING}{pesan}...{Warna.RESET}", end="", flush=True)
        time.sleep(0.08)
        i += 1
    print("\r" + " " * (len(pesan) + 12) + "\r", end="", flush=True)


def cek_koneksi_socket(host="8.8.8.8", port=53, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
        return True
    except socket.error:
        return False


def cek_ping_detail(target, timeout=2):
    """Mengembalikan tuple (status, latency_ms)."""
    is_win = platform.system().lower() == "windows"
    param = "-n" if is_win else "-c"
    timeout_param = "-w" if is_win else "-W"
    timeout_val = str(timeout * 1000) if is_win else str(timeout)

    command = ["ping", param, "1", timeout_param, timeout_val, target]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True
        )
        if result.returncode == 0:
            match = re.search(r"time[=<]\s*([\d.]+)\s*ms", result.stdout, re.IGNORECASE)
            latency = float(match.group(1)) if match else 0.0
            return "ONLINE", round(latency, 1)
        return "OFFLINE", None
    except Exception:
        return "OFFLINE", None


def cek_status_target(target):
    status, _ = cek_ping_detail(target)
    return status


def label_kualitas(latency):
    if latency is None:
        return f"{Warna.MERAH}✖ TERPUTUS{Warna.RESET}"
    if latency < 50:
        return f"{Warna.HIJAU}⚡ CEPAT ({latency} ms){Warna.RESET}"
    if latency < 150:
        return f"{Warna.KUNING}● SEDANG ({latency} ms){Warna.RESET}"
    return f"{Warna.MERAH}▲ LAMBAT ({latency} ms){Warna.RESET}"