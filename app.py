"""Antarmuka Gradio dengan maskot Waspi. Jalankan: python app.py"""
import html

import gradio as gr
from fastapi import FastAPI
import pandas as pd

from model_ai import DetektorPesan

detektor = DetektorPesan()
HASIL_EVAL = detektor.evaluasi()
MAKS_BARIS = 500

NAMA = {"normal": "Normal", "penipuan": "Penipuan", "promo": "Promo"}
WARNA_KELAS = {"normal": "#16a34a", "penipuan": "#dc2626", "promo": "#d97706"}
SARAN = {
    "penipuan": "Jangan klik tautan, jangan kirim uang, OTP, atau PIN. Verifikasi lewat kontak resmi.",
    "promo": "Terlihat seperti iklan. Cek syarat dan pengirimnya sebelum membeli.",
    "normal": "Terlihat wajar. Tetap waspada bila pengirim meminta uang atau data pribadi.",
}
JUDUL = {
    "idle": "Siap memeriksa",
    "normal": "Pesan ini aman",
    "penipuan": "Awas, mencurigakan",
    "promo": "Ini iklan",
    "ragu": "Aku belum yakin",
}
GELEMBUNG = {
    "idle": "Halo, aku Waspi! Tempel pesan yang mencurigakan, aku bantu periksa.",
    "normal": "Tenang, pesan ini terlihat wajar.",
    "penipuan": "Awas! Jangan klik apa pun dan jangan kirim uang atau kode.",
    "promo": "Sepertinya ini promosi. Cek dulu sebelum membeli.",
    "ragu": "Hmm, aku belum yakin. Tolong periksa sendiri ya.",
}

# ---------------------------------------------------------------- maskot Waspi
WARNA_MASKOT = {
    "idle": ("#14b8a6", "#0f766e"),
    "normal": ("#22c55e", "#15803d"),
    "penipuan": ("#ef4444", "#b91c1c"),
    "promo": ("#f59e0b", "#b45309"),
    "ragu": ("#8b5cf6", "#6d28d9"),
}
SENYUM = '<path d="M80 124 Q100 140 120 124" stroke="#0f172a" stroke-width="5" fill="none" stroke-linecap="round"/>'
TAWA = ('<path d="M76 118 Q100 152 124 118 Z" fill="#0f172a"/>'
        '<path d="M88 134 Q100 144 112 134 Q100 128 88 134Z" fill="#fb7185"/>')
MULUT = {
    "idle": SENYUM,
    "normal": TAWA,
    "promo": TAWA,
    "penipuan": '<ellipse cx="100" cy="130" rx="10" ry="12" fill="#0f172a"/>',
    "ragu": '<path d="M78 128 Q89 118 100 128 T122 128" stroke="#0f172a" stroke-width="5" fill="none" stroke-linecap="round"/>',
}
ALIS = {
    "penipuan": ('<line x1="56" y1="60" x2="90" y2="72" stroke="#0f172a" stroke-width="6" stroke-linecap="round"/>'
                 '<line x1="144" y1="60" x2="110" y2="72" stroke="#0f172a" stroke-width="6" stroke-linecap="round"/>'),
    "ragu": ('<line x1="58" y1="64" x2="90" y2="58" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/>'
             '<line x1="112" y1="66" x2="142" y2="66" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/>'),
}
EKSTRA = {
    "normal": '<path d="M166 30 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4z" fill="#fde047" stroke="#ca8a04" stroke-width="1.5"/>',
    "penipuan": '<text x="158" y="48" font-size="46" font-weight="800" fill="#dc2626" font-family="sans-serif">!</text>',
    "promo": ('<g transform="rotate(14 162 34)"><rect x="140" y="18" width="46" height="30" rx="8" fill="#fff" stroke="#b45309" stroke-width="3"/>'
              '<text x="163" y="40" font-size="20" font-weight="800" text-anchor="middle" fill="#b45309" font-family="sans-serif">%</text></g>'),
    "ragu": '<text x="156" y="52" font-size="48" font-weight="800" fill="#7c3aed" font-family="sans-serif">?</text>',
}


def maskot(state="idle", ukuran=190):
    utama, gelap = WARNA_MASKOT[state]
    pupil = 5 if state == "penipuan" else 7
    return f"""
<svg class="waspi waspi-{state}" width="{ukuran}" height="{ukuran}" viewBox="0 0 200 200" role="img" aria-label="Maskot Waspi">
  <defs>
    <linearGradient id="badan-{state}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{utama}"/><stop offset="1" stop-color="{gelap}"/>
    </linearGradient>
  </defs>
  <ellipse cx="100" cy="194" rx="46" ry="6" fill="#0f172a" opacity=".12"/>
  <line x1="100" y1="22" x2="100" y2="8" stroke="{gelap}" stroke-width="5" stroke-linecap="round"/>
  <circle class="lampu" cx="100" cy="6" r="7" fill="{'#fde047' if state != 'penipuan' else '#fef08a'}" stroke="{gelap}" stroke-width="3"/>
  <circle cx="26" cy="118" r="12" fill="{gelap}"/><circle cx="174" cy="118" r="12" fill="{gelap}"/>
  <path d="M100 20 C130 30 160 32 170 36 L170 110 C170 150 135 175 100 188 C65 175 30 150 30 110 L30 36 C40 32 70 30 100 20 Z"
        fill="url(#badan-{state})" stroke="{gelap}" stroke-width="4" stroke-linejoin="round"/>
  <path d="M52 52 Q60 44 78 42" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".45"/>
  <g class="mata"><ellipse cx="75" cy="88" rx="17" ry="19" fill="#fff"/><ellipse cx="125" cy="88" rx="17" ry="19" fill="#fff"/>
  <circle cx="77" cy="90" r="{pupil}" fill="#0f172a"/><circle cx="123" cy="90" r="{pupil}" fill="#0f172a"/>
  <circle cx="80" cy="86" r="2.4" fill="#fff"/><circle cx="126" cy="86" r="2.4" fill="#fff"/></g>
  {ALIS.get(state, "")}
  <circle cx="58" cy="112" r="8" fill="#fb7185" opacity=".35"/><circle cx="142" cy="112" r="8" fill="#fb7185" opacity=".35"/>
  {MULUT[state]}
  {EKSTRA.get(state, "")}
</svg>"""


def kartu_hasil(state, isi, skor=None, kata=None):
    batang = ""
    if skor:
        for k, v in sorted(skor.items(), key=lambda x: x[1], reverse=True):
            batang += (f'<div class="baris"><span class="nama">{NAMA[k]}</span>'
                       f'<div class="trek"><div class="isi" style="width:{v * 100:.1f}%;background:{WARNA_KELAS[k]}"></div></div>'
                       f'<span class="persen">{v * 100:.0f}%</span></div>')
        batang = f'<div class="skor">{batang}</div>'
    chip = ""
    if kata:
        chip = ('<div class="kata"><span>Kata yang memengaruhi:</span>'
                + "".join(f'<b>{html.escape(k)}</b>' for k in kata) + "</div>")
    return f"""
<div class="hasil hasil-{state}">
  <div class="maskot-kotak">{maskot(state)}</div>
  <div class="panel">
    <div class="gelembung">{GELEMBUNG[state]}</div>
    <div class="judul">{JUDUL[state]}</div>
    <div class="isi-saran">{isi}</div>
    {batang}{chip}
  </div>
</div>"""


def bersihkan_kata(k):
    return (k.replace("tokenurl", "[tautan]").replace("tokenuang", "[nominal]").replace("tokenangka", "[angka]")
             .replace("tokentelepon", "[nomor HP]").replace("tokenapk", "[berkas APK]"))


def periksa(pesan):
    """Alur: Gradio menerima input -> fungsi Python -> model AI -> Gradio menampilkan hasil."""
    if not pesan or not pesan.strip():
        raise gr.Error("Tulis atau tempel pesan terlebih dahulu.")
    label, skor, kata = detektor.prediksi(pesan)
    kata = [bersihkan_kata(k) for k in kata]
    if skor[label] < detektor.AMBANG_YAKIN:
        return kartu_hasil("ragu", "Dugaan sementara: <b>%s</b>, tetapi keyakinannya rendah. "
                           "Jangan kirim uang atau kode sebelum yakin." % NAMA[label], skor, kata)
    return kartu_hasil(label, SARAN[label], skor, kata)


def periksa_berkas(path):
    if path is None:
        raise gr.Error("Unggah berkas CSV terlebih dahulu.")
    try:
        df = pd.read_csv(path)
    except Exception:
        raise gr.Error("Berkas tidak bisa dibaca sebagai CSV.")
    if "teks" not in df.columns:
        raise gr.Error("CSV harus memiliki kolom bernama 'teks'.")
    df = df.dropna(subset=["teks"]).head(MAKS_BARIS)
    hasil = [detektor.prediksi(t) for t in df["teks"].astype(str)]
    return pd.DataFrame({
        "teks": df["teks"].tolist(),
        "dugaan": [NAMA[h[0]] for h in hasil],
        "keyakinan (%)": [round(h[1][h[0]] * 100, 1) for h in hasil],
    })


def html_performa():
    lap, label = HASIL_EVAL["laporan"], HASIL_EVAL["label"]
    baris = "".join(
        f'<tr><td><span class="titik" style="background:{WARNA_KELAS[k]}"></span>{NAMA[k]}</td>'
        f'<td>{lap[k]["precision"]:.2f}</td><td>{lap[k]["recall"]:.2f}</td><td>{lap[k]["f1-score"]:.2f}</td></tr>'
        for k in label)
    m = HASIL_EVAL["matriks"]
    kepala = "".join(f"<th>{NAMA[k]}</th>" for k in label)
    isi_m = "".join(
        f"<tr><th>{NAMA[label[i]]}</th>" + "".join(
            f'<td class="{"diag" if i == j else ""}">{m[i][j]}</td>' for j in range(len(label))) + "</tr>"
        for i in range(len(label)))
    return f"""
<div class="stat-grid">
  <div class="stat"><b>{len(detektor.data)}</b><span>pesan rekaan</span></div>
  <div class="stat"><b>3</b><span>kelas</span></div>
  <div class="stat besar"><b>{HASIL_EVAL['akurasi']:.1%}</b><span>akurasi validasi silang 5-fold</span></div>
</div>
<div class="dua">
  <div class="tabel-kartu"><h4>Per kelas</h4>
    <table><tr><th>Kelas</th><th>Presisi</th><th>Recall</th><th>F1</th></tr>{baris}</table></div>
  <div class="tabel-kartu"><h4>Matriks kebingungan (baris = sebenarnya, kolom = dugaan)</h4>
    <table><tr><th></th>{kepala}</tr>{isi_m}</table></div>
</div>"""


HTML_ETIKA = """
<div class="etika-kepala">
  <b>Rujukan utama:</b> SE Menkominfo No. 9 Tahun 2023 tentang Etika Kecerdasan Artifisial.<br>
  <b>Pendukung:</b> Rekomendasi UNESCO tentang Etika AI (2021), UU No. 27 Tahun 2022, Jobin dkk. (2019).
</div>
<div class="etika-grid">
  <div class="etika-kartu"><div class="ikon">🔍</div><h4>Transparansi</h4>
    <p>Skor dan kata yang memengaruhi keputusan ditampilkan.</p></div>
  <div class="etika-kartu"><div class="ikon">🔒</div><h4>Pelindungan data pribadi</h4>
    <p>Kode aplikasi tidak menyimpan pesan ke berkas atau database. CSV unggahan hanya sementara. Dataset latih rekaan.</p></div>
  <div class="etika-kartu"><div class="ikon">🛡️</div><h4>Keamanan</h4>
    <p>Bila model tidak yakin, pengguna diminta memeriksa sendiri.</p></div>
  <div class="etika-kartu"><div class="ikon">🤝</div><h4>Akuntabilitas</h4>
    <p>Hasil hanya dugaan. Keputusan tetap di tangan pengguna.</p></div>
</div>
<div class="etika-batas"><b>Keterbatasan:</b> data latih kecil dan rekaan, sehingga model bisa salah pada gaya pesan baru,
singkatan, atau bahasa daerah.</div>"""

HTML_KEPALA = f"""
<div class="kepala">
  <div class="kepala-maskot">{maskot("idle", 120)}</div>
  <div>
    <div class="kepala-judul">Waspi, penjaga pesanmu</div>
    <div class="kepala-sub">Periksa SMS atau pesan WhatsApp berbahasa Indonesia: normal, penipuan, atau promo?<br>
    <small>Hapus nama, nomor rekening, dan data pribadi sebelum menempelkan pesan.</small></div>
  </div>
</div>"""

CSS = """
.gradio-container {background: linear-gradient(180deg,#ccfbf1 0%,#f0fdfa 220px,#f8fafc 520px) !important;
  max-width: 1100px !important; margin: auto;}
footer {opacity: .6}
.kepala {display:flex; align-items:center; gap:24px; padding:20px 28px; border-radius:24px; color:#fff;
  background: linear-gradient(120deg,#0f766e 0%,#0d9488 55%,#22c55e 130%); box-shadow:0 10px 30px rgba(15,118,110,.25);
  position:relative; overflow:hidden;}
.kepala::after {content:""; position:absolute; right:-60px; top:-60px; width:220px; height:220px; border-radius:50%;
  background:rgba(255,255,255,.10);}
.kepala-maskot {background:rgba(255,255,255,.18); border-radius:50%; padding:10px; flex:none;}
.kepala, .kepala div, .kepala small {color:#fff !important}
.kepala-judul {font-size:2rem; font-weight:800; letter-spacing:-.5px; line-height:1.1;}
.kepala-sub {margin-top:8px; font-size:1rem; opacity:.95}
.kepala-sub small {opacity:.8}
.waspi {animation: waspi-melayang 3.2s ease-in-out infinite; overflow:visible}
.waspi-penipuan {animation: waspi-getar .45s ease-in-out infinite}
.waspi .mata {transform-box:fill-box; transform-origin:center; animation: waspi-kedip 4.5s infinite}
.waspi .lampu {animation: waspi-lampu 1.6s ease-in-out infinite}
.waspi-penipuan .lampu {animation-duration:.5s}
@keyframes waspi-melayang {0%,100%{transform:translateY(0)} 50%{transform:translateY(-8px)}}
@keyframes waspi-getar {0%,100%{transform:rotate(-2deg)} 50%{transform:rotate(2deg)}}
@keyframes waspi-kedip {0%,92%,100%{transform:scaleY(1)} 96%{transform:scaleY(.08)}}
@keyframes waspi-lampu {0%,100%{opacity:1} 50%{opacity:.35}}
.hasil {display:flex; gap:22px; align-items:center; flex-wrap:wrap; background:#fff; border-radius:22px; padding:20px;
  border:2px solid #e2e8f0; box-shadow:0 8px 24px rgba(15,23,42,.06); min-height:260px; color:#0f172a}
.hasil-idle {border-color:#99f6e4} .hasil-normal {border-color:#86efac} .hasil-penipuan {border-color:#fca5a5}
.hasil-promo {border-color:#fcd34d} .hasil-ragu {border-color:#c4b5fd}
.maskot-kotak {flex:none; margin:0 auto}
.panel {flex:1; min-width:240px}
.gelembung {display:inline-block; background:#f1f5f9; border-radius:16px 16px 16px 4px; padding:8px 14px;
  font-size:.92rem; color:#334155; margin-bottom:10px}
.judul {font-size:1.6rem; font-weight:800; margin-bottom:4px}
.hasil-normal .judul {color:#15803d} .hasil-penipuan .judul {color:#b91c1c} .hasil-promo .judul {color:#b45309}
.hasil-ragu .judul {color:#6d28d9} .hasil-idle .judul {color:#0f766e}
.isi-saran {color:#475569; margin-bottom:12px}
.skor .baris {display:flex; align-items:center; gap:10px; margin:6px 0}
.skor .nama {width:76px; font-weight:600; font-size:.9rem}
.skor .trek {flex:1; height:12px; background:#e2e8f0; border-radius:99px; overflow:hidden}
.skor .isi {height:100%; border-radius:99px; transition:width .6s}
.skor .persen {width:42px; text-align:right; font-variant-numeric:tabular-nums; font-size:.9rem; color:#334155}
.kata {margin-top:12px; display:flex; flex-wrap:wrap; gap:6px; align-items:center; font-size:.85rem; color:#64748b}
.kata b {background:#ecfeff; color:#0f766e; border:1px solid #99f6e4; border-radius:99px; padding:2px 10px; font-weight:600}
.stat-grid {display:grid; grid-template-columns:repeat(3,1fr); gap:14px; margin-bottom:16px}
.stat {background:#fff; border:2px solid #e2e8f0; border-radius:18px; padding:16px; text-align:center; color:#0f172a}
.stat b {display:block; font-size:2rem; color:#0f766e} .stat span {color:#64748b; font-size:.9rem}
.stat.besar {background:linear-gradient(120deg,#0f766e,#22c55e); border:none}
.stat.besar b, .stat.besar span {color:#fff}
.dua {display:grid; grid-template-columns:1fr 1fr; gap:14px}
.tabel-kartu {background:#fff; border:2px solid #e2e8f0; border-radius:18px; padding:16px; color:#0f172a}
.tabel-kartu h4 {margin:0 0 10px; font-size:.95rem; color:#334155}
.tabel-kartu table {width:100%; border-collapse:collapse; font-size:.95rem}
.tabel-kartu th, .tabel-kartu td {padding:7px 6px; border-bottom:1px solid #f1f5f9; text-align:center}
.tabel-kartu td:first-child, .tabel-kartu th:first-child {text-align:left}
.tabel-kartu td.diag {background:#dcfce7; font-weight:700}
.titik {display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:8px}
.etika-kepala, .etika-batas {background:#fff; border:2px solid #e2e8f0; border-radius:18px; padding:16px; color:#334155; line-height:1.6}
.etika-batas {background:#fffbeb; border-color:#fcd34d; margin-top:14px}
.etika-grid {display:grid; grid-template-columns:repeat(2,1fr); gap:14px; margin-top:14px}
.etika-kartu {background:#fff; border:2px solid #e2e8f0; border-radius:18px; padding:16px; color:#0f172a}
.etika-kartu .ikon {font-size:1.8rem} .etika-kartu h4 {margin:6px 0 4px} .etika-kartu p {margin:0; color:#475569}
button.primary, .primary {font-weight:700 !important; border-radius:14px !important}
@media (max-width:700px){.kepala{flex-direction:column; text-align:center}.dua,.etika-grid,.stat-grid{grid-template-columns:1fr}}
"""

# Paksa mode terang agar warna kartu dan maskot konsisten.
JS_TERANG = """() => {
  const u = new URL(window.location);
  if (u.searchParams.get('__theme') !== 'light') { u.searchParams.set('__theme', 'light'); window.location.href = u.href; }
}"""

TEMA = gr.themes.Soft(
    primary_hue="teal", secondary_hue="amber", neutral_hue="slate",
    radius_size="lg", font=[gr.themes.GoogleFont("Nunito"), "ui-sans-serif", "system-ui", "sans-serif"],
)

# delete_cache: berkas unggahan dihapus berkala (cek tiap 10 menit, umur lebih dari 10 menit)
with gr.Blocks(title="Waspi - Deteksi Pesan Penipuan", delete_cache=(600, 600), analytics_enabled=False) as demo:
    gr.HTML(HTML_KEPALA)
    with gr.Tab("🔎 Periksa pesan"):
        with gr.Row(equal_height=False):
            with gr.Column(scale=5):
                masukan = gr.Textbox(label="Isi pesan", lines=6, placeholder="Tempel pesan di sini...")
                tombol = gr.Button("Periksa sekarang", variant="primary", size="lg")
                gr.Examples([
                    "Selamat! Anda menang undian 50 juta, klaim di hadiah.example",
                    "Besok kelas pindah ke ruang 512 ya",
                    "Diskon 30% semua minuman hari ini di kantin",
                ], inputs=masukan, label="Coba contoh")
            with gr.Column(scale=6):
                hasil = gr.HTML(kartu_hasil("idle", "Hasil pemeriksaan akan muncul di sini."))
        tombol.click(periksa, inputs=masukan, outputs=hasil)
    with gr.Tab("📄 Periksa berkas CSV"):
        gr.Markdown(f"Unggah CSV dengan kolom `teks` (maksimal {MAKS_BARIS} baris).")
        berkas = gr.File(label="Berkas CSV", file_types=[".csv"], type="filepath")
        tombol2 = gr.Button("Periksa semua", variant="primary")
        tabel = gr.Dataframe(label="Hasil", wrap=True)
        tombol2.click(periksa_berkas, inputs=berkas, outputs=tabel)
    with gr.Tab("📊 Performa model"):
        gr.HTML(html_performa())
    with gr.Tab("⚖️ Etika AI"):
        gr.HTML(HTML_ETIKA)

# Integrasi Gradio dengan FastAPI untuk deployment di Vercel.
# Vercel mencari variabel tingkat atas bernama "app".
app = gr.mount_gradio_app(
    FastAPI(),
    demo,
    path="/"
)

# Menjalankan aplikasi secara lokal tetap menggunakan Gradio.
if __name__ == "__main__":
    demo.launch(theme=TEMA, css=CSS, js=JS_TERANG)
