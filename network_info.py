import platform
import socket
import struct
import uuid


def get_local_ip():
  """Mendapatkan alamat IP lokal perangkat."""
  try:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
      # Tidak mengirim paket, hanya mengecek IP interface keluar
      s.connect(("8.8.8.8", 80))
      return s.getsockname()[0]
  except OSError:
    try:
      return socket.gethostbyname(socket.gethostname())
    except OSError:
      return "127.0.0.1"


def get_mac_address():
  """Mendapatkan alamat MAC perangkat."""
  mac_int = uuid.getnode()
  return ":".join(
      f"{(mac_int >> shift) & 0xFF:02X}" for shift in range(40, -1, -8)
  )


def get_default_gateway():
  """Mendapatkan interface aktif dan default gateway di Linux."""
  try:
    with open("/proc/net/route", "r", encoding="utf-8") as f:
      next(f)  # Lewati baris header
      for line in f:
        parts = line.strip().split()
        if len(parts) < 4:
          continue
        interface, destination, gateway_hex, flags = (
            parts[0],
            parts[1],
            parts[2],
            parts[3],
        )
        if destination == "00000000" and (int(flags, 16) & 2):
          gateway_ip = socket.inet_ntoa(struct.pack("=L", int(gateway_hex, 16)))
          return interface, gateway_ip
  except (OSError, ValueError, StopIteration):
    pass
  return "Tidak diketahui", "Tidak diketahui"


def get_network_info():
  """Mengumpulkan semua informasi jaringan ke dalam dictionary."""
  interface, gateway = get_default_gateway()
  return {
      "hostname": socket.gethostname(),
      "local_ip": get_local_ip(),
      "mac_address": get_mac_address(),
      "interface": interface,
      "gateway": gateway,
      "os": f"{platform.system()} {platform.release()}",
  }


def display_network_info(info):
  """Menampilkan informasi jaringan ke terminal."""
  print("=== Informasi Jaringan ===")
  print(f"Hostname      : {info['hostname']}")
  print(f"IP Lokal      : {info['local_ip']}")
  print(f"MAC Address   : {info['mac_address']}")
  print(f"Interface     : {info['interface']}")
  print(f"Gateway       : {info['gateway']}")
  print(f"Sistem Operasi: {info['os']}")


if __name__ == "__main__":
  data = get_network_info()
  display_network_info(data)