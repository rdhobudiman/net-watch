import os
import csv
from datetime import datetime


def simpan_ke_csv(filename, baris_data):
    folder = os.path.dirname(filename)
    if folder:
        os.makedirs(folder, exist_ok=True)

    file_ada = os.path.isfile(filename) and os.path.getsize(filename) > 0
    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_ada:
            writer.writerow(["Timestamp", "Target", "Status", "Latency (ms)", "Total OK", "Total Fail"])
        writer.writerow(baris_data)


def simpan_ringkasan_txt(filename, target, total_cek, sukses, gagal, avg_latency, riwayat):
    folder = os.path.dirname(filename)
    if folder:
        os.makedirs(folder, exist_ok=True)

    waktu_simpan = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    persen = (sukses / total_cek * 100) if total_cek > 0 else 0
    avg_text = f"{avg_latency:.1f} ms" if avg_latency is not None else "-"

    with open(filename, mode="w", encoding="utf-8") as file:
        file.write("=== RINGKASAN LAPORAN MONITORING NET-WATCH ===\n")
        file.write(f"Waktu Dibuat : {waktu_simpan}\n")
        file.write(f"Target       : {target}\n")
        file.write(f"Total Cek    : {total_cek}\n")
        file.write(f"Berhasil     : {sukses}\n")
        file.write(f"Gagal        : {gagal}\n")
        file.write(f"Avg Latency  : {avg_text}\n")
        file.write(f"Uptime Rate  : {persen:.2f}%\n")
        file.write("\n--- RIWAYAT PENGECEKAN ---\n")
        for baris in riwayat:
            file.write(baris + "\n")
        file.write("\n--- TIM PENGEMBANG ---\n")
        file.write("Ridho Budiman (Lead, Integration, Monitoring & Report)\n")
        file.write("Ilham Mukharifin Al-Zen (Network Checker)\n")
        file.write("Muhammad Ridwan Hidayatullah (Network Information)\n")


def simpan_laporan_html(filename, target, total_cek, sukses, gagal, avg_latency, riwayat):
    folder = os.path.dirname(filename)
    if folder:
        os.makedirs(folder, exist_ok=True)

    waktu_simpan = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    persen = (sukses / total_cek * 100) if total_cek > 0 else 0
    avg_text = f"{avg_latency:.1f} ms" if avg_latency is not None else "-"
    baris_html = "".join(f"<li>{baris}</li>" for baris in riwayat)

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Laporan NET-WATCH - {target}</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; background: #ffffff; color: #111827; max-width: 820px; margin: 40px auto; padding: 0 20px; }}
  h1 {{ margin-bottom: 4px; }}
  .sub {{ color: #6b7280; font-size: 14px; margin-bottom: 24px; }}
  .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 24px; }}
  .card {{ border: 1px solid #e5e7eb; border-radius: 10px; padding: 14px; }}
  .label {{ font-size: 12px; color: #6b7280; text-transform: uppercase; }}
  .val {{ font-size: 22px; font-weight: 700; margin-top: 4px; }}
  .ok {{ color: #059669; }} .fail {{ color: #dc2626; }}
  .bar-bg {{ background: #e5e7eb; height: 12px; border-radius: 99px; overflow: hidden; margin-bottom: 24px; }}
  .bar-fill {{ background: {'#059669' if persen >= 80 else '#d97706' if persen >= 50 else '#dc2626'}; width: {persen:.1f}%; height: 100%; }}
  ul {{ list-style: none; padding: 0; border: 1px solid #e5e7eb; border-radius: 10px; }}
  li {{ padding: 10px 14px; border-bottom: 1px solid #f3f4f6; font-family: monospace; font-size: 13px; }}
  li:last-child {{ border-bottom: none; }}
  .team {{ margin-top: 24px; font-size: 13px; color: #4b5563; }}
</style>
</head>
<body>
  <h1>Laporan Monitoring NET-WATCH</h1>
  <div class="sub">Target: <b>{target}</b> &bull; Dibuat pada {waktu_simpan}</div>
  <div class="grid">
    <div class="card"><div class="label">Total Cek</div><div class="val">{total_cek}</div></div>
    <div class="card"><div class="label">Berhasil</div><div class="val ok">{sukses}</div></div>
    <div class="card"><div class="label">Gagal</div><div class="val fail">{gagal}</div></div>
    <div class="card"><div class="label">Avg Latency</div><div class="val">{avg_text}</div></div>
  </div>
  <div class="label" style="margin-bottom:6px;">Uptime Rate: {persen:.2f}%</div>
  <div class="bar-bg"><div class="bar-fill"></div></div>
  <h3>Riwayat Pengecekan</h3>
  <ul>{baris_html}</ul>
  <div class="team">
    <b>Tim Pengembang:</b> Ridho Budiman (main.py, monitor.py, report.py) &bull;
    Ilham Mukharifin Al-Zen (network_checker.py) &bull;
    Muhammad Ridwan Hidayatullah (network_info.py)
  </div>
</body>
</html>"""

    with open(filename, mode="w", encoding="utf-8") as file:
        file.write(html)
