# Deteksi Pesan Penipuan (Proyek II Kecerdasan Buatan 2026)

Aplikasi web berbasis **Gradio** yang mengklasifikasikan SMS/pesan berbahasa Indonesia menjadi
**Normal**, **Penipuan**, atau **Promo**, lengkap dengan tingkat keyakinan model, agar pengguna lebih waspada.

- **Tema:** Natural Language Processing (NLP)
- **Algoritma:** TF-IDF + Multinomial Naive Bayes (scikit-learn)
- **Kelompok 7:** Miftahul Jannah Siregar (11S24007), Dea Maranata Siregar (11S24008), Giva Violen Pardede (11S24054)
- **Etika AI (rujukan):** SE Menkominfo No. 9 Tahun 2023 tentang Etika Kecerdasan Artifisial;
  UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi; UNESCO Recommendation on the Ethics of AI (2021)

## Struktur Berkas

| Berkas | Fungsi |
|---|---|
| `app.py` | Antarmuka Gradio bertema maskot Waspi (4 tab: Periksa pesan, Periksa berkas CSV, Performa model, Etika AI) |
| `model_ai.py` | Kelas AI `DetektorPesan`: praproses, TF-IDF, Multinomial Naive Bayes, evaluasi |
| `buat_dataset.py` | Skrip pembuat `dataset_pesan.csv` |
| `dataset_pesan.csv` | Dataset latih/uji (180 pesan) |
| `contoh_uji.csv` | Contoh berkas untuk tab "Periksa berkas CSV" |
| `requirements.txt` | Daftar pustaka |
| `gambar/`, `screenshot/` | Diagram rancangan dan tangkapan layar aplikasi untuk laporan |

## Dataset

`dataset_pesan.csv` memiliki dua kolom: `teks` (isi pesan) dan `label` (`normal`, `penipuan`, `promo`).

| Kelas | Jumlah | Rata-rata kata/pesan | Isi |
|---|---|---|---|
| normal | 60 | 8,1 | Percakapan sehari-hari: kuliah, keluarga, teman, tugas |
| penipuan | 60 | 11,1 | Hadiah palsu, minta OTP/PIN, phishing tautan, APK berbahaya, pinjol, investasi bodong, mengaku kerabat/bank |
| promo | 60 | 9,3 | Iklan diskon, paket data, voucher, penawaran toko |
| **Total** | **180** | 9,5 | Seimbang (60 per kelas), tanpa pesan duplikat |

Catatan penting:
- Semua pesan adalah **data sintetis (rekaan)** yang ditulis tim; bukan pesan asli milik orang lain, sehingga
  tidak memuat data pribadi. Nomor telepon (`0812000000xx`), rekening (`00001111xx`), dan tautan (`*.example`) hanyalah contoh fiktif.
- Memenuhi syarat dataset minimal 100 data pada panduan proyek.
- Untuk membuat ulang: `python buat_dataset.py`. Untuk menambah data, tambahkan baris pada skrip lalu jalankan ulang.
- Berkas CSV yang diunggah ke aplikasi harus memiliki kolom `teks` (maksimal 500 baris), contohnya `contoh_uji.csv`.

## Cara Kerja Singkat

1. **Praproses** (`bersihkan`): huruf kecil; tautan, nomor HP, nominal uang, angka, dan berkas `.apk` diganti penanda (`tokenurl`, `tokentelepon`, `tokenuang`, `tokenangka`, `tokenapk`); tanda baca dibuang.
2. **TF-IDF**: unigram + bigram, `sublinear_tf=True`.
3. **Multinomial Naive Bayes**: `alpha=0.3`, menghasilkan probabilitas tiap kelas.
4. **Keluaran**: kelas dengan probabilitas tertinggi. Jika di bawah 0,60, aplikasi menyatakan "Model belum yakin". Aplikasi juga menampilkan kata yang paling memengaruhi keputusan.

Alur integrasi: Pengguna memasukkan data -> Gradio menerima input -> Fungsi Python memproses input -> Model AI melakukan inferensi -> Gradio menampilkan hasil.

## Hasil Evaluasi (validasi silang 5-fold)

Akurasi: **86,7%**

| Kelas | Presisi | Recall | F1 |
|---|---|---|---|
| normal | 0,91 | 0,80 | 0,85 |
| penipuan | 0,82 | 0,90 | 0,86 |
| promo | 0,89 | 0,90 | 0,89 |

Matriks kebingungan (baris = sebenarnya, kolom = prediksi; urutan normal, penipuan, promo):

```
[[48  7  5]
 [ 4 54  2]
 [ 1  5 54]]
```

## Cara Menjalankan

```
python -m venv .venv
.venv\Scripts\activate        # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python model_ai.py            # lihat akurasi model
python app.py                 # buka http://127.0.0.1:7860
```

Cara cepat: Windows klik dua kali `jalankan.bat`; Mac/Linux jalankan `./jalankan.sh`.
Panduan lengkap dan pemecahan masalah ada di `Cara Menjalankan Aplikasi.docx`.

## Etika Penggunaan AI

- **Transparansi:** skor tiap kelas dan kata yang memengaruhi keputusan ditampilkan.
- **Pelindungan data pribadi (UU No. 27/2022):** pesan pengguna tidak disimpan ke berkas atau basis data; berkas CSV unggahan dihapus berkala; dataset latih rekaan.
- **Akuntabilitas dan pengawasan manusia:** hasil hanya dugaan, keputusan tetap di tangan pengguna.
- **Keamanan:** bila model tidak yakin, pengguna diminta memeriksa sendiri.

## Keterbatasan

Data latih kecil (180) dan rekaan, sehingga model dapat salah pada gaya pesan baru, singkatan, bahasa daerah, atau penipuan jenis baru. Aplikasi adalah alat bantu, bukan pengganti kewaspadaan pengguna.
