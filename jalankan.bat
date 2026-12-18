@echo off
REM Menjalankan aplikasi Deteksi Pesan Penipuan (Windows)
cd /d "%~dp0"
if not exist .venv (
  echo Membuat lingkungan virtual...
  python -m venv .venv
)
call .venv\Scripts\activate
pip install -r requirements.txt
echo Aplikasi dibuka di http://127.0.0.1:7860 (tutup dengan Ctrl+C)
python app.py
pause
