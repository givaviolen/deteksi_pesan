#!/usr/bin/env bash
# Menjalankan aplikasi Deteksi Pesan Penipuan (Mac/Linux)
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo "Aplikasi dibuka di http://127.0.0.1:7860 (tutup dengan Ctrl+C)"
python app.py
