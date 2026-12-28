"""
Network Checker - Cek koneksi internet / host / port

Cara pakai:
    # Cek koneksi internet saja
    python network_checker.py

    # Cek internet + host tertentu
    python network_checker.py google.com

    # Cek ke IP dengan port tertentu
    python network_checker.py 8.8.8.8 -p 53

    # Cek HTTPS (port 443)
    python network_checker.py github.com -p 443

    # Atur timeout 5 detik
    python network_checker.py example.com --timeout 5

    # Tanpa warna (untuk log / Windows)
    python network_checker.py --no-color
"""

