import os
import time
from datetime import datetime
from network_checker import cek_ping_detail, Warna
from report import simpan_ke_csv, simpan_ringkasan_txt, simpan_laporan_html


def buat_bar_uptime(persen, panjang=20):
    terisi = int((persen / 100) * panjang)
    kosong = panjang - terisi
    warna = Warna.HIJAU if persen >= 80 else (Warna.KUNING if persen >= 50 else Warna.MERAH)
    return f"{warna}{'█' * terisi}{Warna.ABU}{'░' * kosong}{Warna.RESET}"


def buat_sparkline(data_ms, maks_batang=20):
    if not data_ms:
        return f"{Warna.ABU}-{Warna.RESET}"
    simbol = "▁▂▃▄▅▆▇█"
    potongan = data_ms[-maks_batang:]
    terendah = min(potongan)
    tertinggi = max(potongan)
    rentang = (tertinggi - terendah) or 1
    hasil = ""
    for nilai in potongan:
        idx = int(((nilai - terendah) / rentang) * (len(simbol) - 1))
        warna = Warna.HIJAU if nilai < 50 else (Warna.KUNING if nilai < 150 else Warna.MERAH)
        hasil += f"{warna}{simbol[idx]}{Warna.RESET}"
    return hasil


def mulai_monitoring(
    target,
    interval=5,
    jumlah_cek=None,
    csv_file="reports/monitoring_history.csv",
    txt_file="reports/laporan_monitoring.txt",
    html_file="reports/laporan_monitoring.html"
):
    os.makedirs("reports", exist_ok=True)

    sukses = 0
    gagal = 0
    total = 0
    latencies = []
    riwayat_txt = []
    status_sebelumnya = None

    judul = f"MONITORING: {target}"
    lebar = max(len(judul) + 10, 64)

    print(f"\n{Warna.CYAN}{Warna.TEBAL}╔{'═' * lebar}╗")
    print(f"║{judul.center(lebar)}║")
    print(f"╚{'═' * lebar}╝{Warna.RESET}")
    print(f"{Warna.ABU}Interval: {interval}s | Target: {target} | Tekan {Warna.KUNING}Ctrl+C{Warna.ABU} untuk selesai{Warna.RESET}\n")
    print(f"{Warna.TEBAL}{'NO':<4} {'WAKTU':<20} {'STATUS':<11} {'LATENCY':<10} {'OK/FAIL':<9} {'KETERANGAN'}{Warna.RESET}")
    print(f"{Warna.ABU}{'─' * lebar}{Warna.RESET}")

    try:
        while True:
            total += 1
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            status, latency = cek_ping_detail(target)

            if status == "ONLINE":
                sukses += 1
                lat_text = f"{latency} ms" if latency is not None else "-"
                if latency is not None:
                    latencies.append(latency)
                badge = f"{Warna.HIJAU}● ONLINE {Warna.RESET}"
            else:
                gagal += 1
                lat_text = "-"
                badge = f"{Warna.MERAH}● OFFLINE{Warna.RESET}"

            notif = ""
            if status_sebelumnya is not None and status != status_sebelumnya:
                print("\a", end="")
                notif = (
                    f"{Warna.MERAH}[!] TERPUTUS{Warna.RESET}"
                    if status == "OFFLINE"
                    else f"{Warna.HIJAU}[✓] PULIH{Warna.RESET}"
                )
            elif status == "ONLINE" and latency is not None and latency >= 150:
                notif = f"{Warna.KUNING}Ping tinggi{Warna.RESET}"
            status_sebelumnya = status

            ok_fail = f"{Warna.HIJAU}{sukses}{Warna.RESET}/{Warna.MERAH}{gagal}{Warna.RESET}"
            print(f"{total:<4} {Warna.ABU}{timestamp:<20}{Warna.RESET} {badge}  {lat_text:<10} {ok_fail:<18} {notif}")

            riwayat_txt.append(
                f"[{timestamp}] #{total} {target} -> {status} | {lat_text} (OK:{sukses} | FAIL:{gagal})"
            )
            simpan_ke_csv(csv_file, [timestamp, target, status, lat_text, sukses, gagal])

            if jumlah_cek is not None and total >= jumlah_cek:
                break

            time.sleep(interval)

    except KeyboardInterrupt:
        print(f"\n{Warna.KUNING}[!] Monitoring dihentikan oleh pengguna.{Warna.RESET}")

    finally:
        avg_lat = (sum(latencies) / len(latencies)) if latencies else None
        simpan_ringkasan_txt(txt_file, target, total, sukses, gagal, avg_lat, riwayat_txt)
        simpan_laporan_html(html_file, target, total, sukses, gagal, avg_lat, riwayat_txt)

        persen = (sukses / total * 100) if total > 0 else 0
        avg_text = f"{avg_lat:.1f} ms" if avg_lat is not None else "-"
        min_max = f"{min(latencies):.1f} / {max(latencies):.1f} ms" if latencies else "-"
        bar = buat_bar_uptime(persen)
        spark = buat_sparkline(latencies)

        print(f"\n{Warna.CYAN}{Warna.TEBAL}╔{'═' * 48}╗")
        print(f"║{'RINGKASAN MONITORING'.center(48)}║")
        print(f"╠{'═' * 48}╣")
        print(f"║{Warna.RESET} Total Cek     : {total:<30}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} Berhasil      : {Warna.HIJAU}{sukses:<30}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} Gagal         : {Warna.MERAH}{gagal:<30}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} Avg Latency   : {avg_text:<30}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} Min / Max     : {min_max:<30}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} Uptime Rate   : {persen:>6.2f}%{'':<23}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} Bar Uptime    : {bar}{'':<10}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} Tren Latency  : {spark:<30}{Warna.CYAN} ║")
        print(f"╠{'═' * 48}╣")
        print(f"║{Warna.RESET} {Warna.ABU}CSV :{Warna.RESET} {csv_file:<40}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} {Warna.ABU}TXT :{Warna.RESET} {txt_file:<40}{Warna.CYAN} ║")
        print(f"║{Warna.RESET} {Warna.ABU}HTML:{Warna.RESET} {html_file:<40}{Warna.CYAN} ║")
        print(f"╚{'═' * 48}╝{Warna.RESET}")
