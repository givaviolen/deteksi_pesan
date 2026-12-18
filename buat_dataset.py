"""Membuat dataset_pesan.csv. Semua pesan REKAAN (data sintetis), bukan pesan asli milik orang."""
import csv

NORMAL = """Nanti jadi kerja kelompok jam 4 di perpustakaan ya
Bu, saya izin terlambat masuk kelas karena ban motor bocor
Tolong kirim file laporan praktikum yang kemarin dong
Mama sudah transfer uang bulanan, cek ya nak
Rapat himpunan dipindah ke ruang 512 besok sore
Kamu sudah makan belum? Jangan begadang terus
Pak, apakah tugas boleh dikumpulkan dalam bentuk pdf?
Aku lagi di jalan, sekitar 10 menit lagi sampai
Selamat ulang tahun, semoga sehat dan lancar kuliahnya
Jangan lupa bawa charger laptop ke lab
Dosennya berhalangan hadir, kelas diganti hari Jumat
Boleh pinjam catatan kalkulus kamu minggu ini?
Ini link repository proyek kita, silakan push bagian masing-masing
Paketmu sudah aku titip di pos satpam asrama
Besok ujian jam 8, jangan sampai kesiangan
Terima kasih sudah bantu debugging semalam
Uang kas bulan ini 20000, bayar ke bendahara ya
Kode errornya muncul di baris 45, coba kamu cek
Ayah jemput hari Sabtu jam 9 pagi
Nanti malam mau titip nasi goreng nggak?
Slide presentasi sudah aku rapikan, tinggal bagian kesimpulan
Maaf baru balas, tadi baterai hp habis
Jadwal bimbingan saya hari Rabu pukul 13.00, mohon konfirmasi
Kalau sudah sampai rumah kabari ya
Aku transfer balik uang makan kemarin 35 ribu, sudah masuk?
Nomorku ganti, ini Rina teman sekelas SMA, simpan ya
Hadiah untuk Dina kita beli bareng saja, patungan 25000
Pihak bank tadi bilang kartu ATM ku sudah bisa diambil di cabang
Kata sandi wifi kos sudah diganti, nanti aku kasih tahu langsung
Menang atau kalah nanti yang penting tim kita tampil bagus
Pulsa listrik kos tinggal sedikit, siapa giliran beli?
Dokumen proyek ada di drive, cek link yang aku kirim di grup
Besok kita presentasi, pakai kemeja putih
Aku sakit, tolong bilang ke asisten kalau tidak bisa hadir
Sudah aku review kodenya, ada dua fungsi yang perlu diperbaiki
Ibu masak rendang, pulang ya akhir pekan ini
Print kan tugas aku sekalian, nanti uangnya aku ganti
Antrian di klinik panjang, mungkin aku telat
Nilai kuis sudah keluar di e-learning kampus
Kamu kelompok berapa untuk proyek kecerdasan buatan?
Tolong angkat jemuran, sudah mulai hujan
Futsal jadi malam ini, kumpul di gerbang jam 7
Saya sudah mengirim email berisi proposal, mohon dicek Pak
Kunci kamar aku taruh di bawah pot
Segera ke ruang dosen, Bu Maria mencari kamu
Formulir beasiswa harus diserahkan ke bagian kemahasiswaan sebelum Jumat
Dapat salam dari nenek, katanya jaga kesehatan
Aku sudah pesan tiket bus untuk pulang liburan
Data latihnya masih kurang, tambah 20 baris lagi ya
Selamat pagi Pak, izin bertanya mengenai format laporan akhir
Rekening kas himpunan sudah dipegang bendahara baru
Bisa telepon sebentar? Ada yang mau dibahas soal acara
Videonya sudah aku edit, tinggal diunggah ke YouTube
Jangan lupa isi presensi online sebelum jam 10
Warung depan tutup, kita makan di kantin saja
Aku kirim foto papan tulis tadi ya
Kakak sudah daftar wisuda, doakan lancar
Server lab mati, praktikum ditunda sampai besok
Makasih traktirannya tadi siang
Deadline proyek akhir minggu ke-15, ayo mulai cicil"""

PENIPUAN = """SELAMAT! Nomor anda terpilih memenangkan hadiah Rp175.000.000. Klaim di hadiah-resmi.example
Akun bank anda akan diblokir hari ini. Segera verifikasi data di verif-akun.example
Mama minta pulsa 50rb ke nomor baru ini 081200000001, penting jangan telepon dulu
Anda mendapat cek senilai 100 juta dari undian akhir tahun, hubungi 081200000002
Kirim kode OTP yang baru masuk ke hp kamu, tadi saya salah kirim
Pinjaman cepat cair tanpa jaminan tanpa BI checking, WA 081200000003
Paket anda tertahan di gudang. Unduh aplikasi resi.apk untuk melihat
Undangan pernikahan digital, silakan buka file undangan.apk berikut
Rekening anda terdeteksi transaksi mencurigakan, balas dengan PIN untuk membatalkan
Kerja sampingan like video dibayar 500 ribu per hari, deposit awal 100 ribu saja
Pemenang giveaway! Bayar pajak hadiah 750.000 ke rekening 0000111122 agar motor dikirim
Tarif transfer bank berubah jadi 150.000 per bulan, tolak di formulir-tarif.example
Anak ibu kecelakaan dan sekarang di rumah sakit, segera transfer biaya operasi
Poin kartu anda 98000 akan hangus malam ini, tukarkan di poin-tukar.example
Saya petugas bank, mohon sebutkan nomor kartu dan tiga angka di belakangnya
Investasi modal 200 ribu jadi 2 juta dalam 3 jam, dijamin tanpa rugi
Bansos tahap 3 sudah cair, daftar dengan NIK dan foto KTP di bansos-cair.example
Anda terkena tilang elektronik, cek bukti pelanggaran di tilang.apk
Selamat anda lolos rekrutmen, transfer biaya seragam 350.000 untuk lanjut
Tolong transfer dulu ke rekening teman saya 0000222233, nanti sore saya ganti, ini bosmu
Nomor WhatsApp anda akan dinonaktifkan, kirim kode verifikasi 6 digit sekarang
Dana gratis 300rb untuk 100 orang pertama, klik dana-gratis.example dan masukkan PIN
Tagihan listrik anda menunggak, listrik diputus 1 jam lagi, bayar ke 081200000004
Hadiah mobil dari undian operator, hubungi manajer kami segera, jangan sampai hangus
Upgrade jadi nasabah prioritas gratis, isi username dan password di prioritas.example
Pak ini nomor baru saya, dompet saya hilang, bisa pinjam 2 juta dulu?
Akun marketplace anda login di perangkat asing, amankan di aman-akun.example
Jual hp lelang bea cukai murah 800 ribu, transfer DP sekarang
Anda berhak menerima pengembalian dana, kirim foto KTP dan buku tabungan
Gabung grup trading sinyal pasti profit, setor deposit minimal 500rb
Slot gacor hari ini, daftar dan deposit langsung maxwin di gacor77.example
Selamat nomor anda dapat subsidi kuota 100GB, klaim dengan login di kuota-subsidi.example
Kartu ATM anda kami bekukan, hubungi call center 081200000005 untuk aktivasi
Bantu ketik captcha digaji 1 juta per hari, bayar biaya pendaftaran dulu
Surat panggilan dari pengadilan, buka dokumen surat.apk segera
Kamu ada di foto ini? Lihat sekarang di foto-viral.example
Pencairan pinjaman 20 juta disetujui, bayar biaya admin 500 ribu dulu
Verifikasi ulang e-wallet anda dalam 24 jam atau saldo hangus, klik cek-saldo.example
Anda terpilih umrah gratis, cukup bayar biaya paspor ke panitia
Kurir: alamat tidak lengkap, bayar ongkos kirim ulang di kirim-ulang.example
Maaf salah transfer 1.500.000 ke rekening anda, mohon kembalikan ke 0000333344
Jasa pelunas hutang pinjol, kirim data KTP dan kontak darurat
Info CPNS jalur khusus tanpa tes, siapkan mahar 25 juta
Token listrik gratis dari pemerintah, masukkan nomor meter dan OTP di token-gratis.example
Akun media sosial anda melanggar hak cipta, banding dengan password di banding.example
Menang undian belanja 50 juta, kirim biaya materai 250rb hari ini juga
Pak guru butuh bantuan, belikan voucher game 5 lembar lalu kirim kodenya
Ada kiriman uang dari luar negeri tertahan, bayar bea 2 juta untuk mencairkan
Klik link ini untuk dapat THR dari bank, kuota terbatas thr-bank.example
Pemberitahuan: SIM card anda akan hangus, balas dengan NIK dan nomor KK
Robot trading otomatis profit 30 persen per hari, transfer modal sekarang
Selamat anda dapat kulkas gratis, cukup transfer ongkir 150.000
Data anda bocor, amankan segera dengan memasukkan PIN di lindungi.example
Lowongan admin online gaji 8 juta tanpa pengalaman, deposit jaminan 300 ribu
Ini kurir, klik foto paket anda paket-foto.apk
Beasiswa 15 juta untuk anda, bayar biaya administrasi 200 ribu ke panitia
Limit paylater dinaikkan jadi 30 juta, kirim kode OTP untuk aktivasi
Tante, hp ku rusak, ini nomor sementara, tolong kirim uang 700rb sekarang ya
Anda memiliki dana pensiun belum diambil, daftar di klaim-dana.example
Penggandaan uang amanah, setor 1 juta jadi 10 juta, hubungi 081200000006"""

PROMO = """Diskon 50% semua menu kopi hari ini di Kedai Senja, buruan mampir
Promo gajian: beli 2 gratis 1 untuk kaos polos sampai tanggal 28
Paket internet 25GB hanya Rp65.000, aktifkan lewat menu *123#
Flash sale jam 12 siang, sepatu mulai 99 ribu di aplikasi kami
Member Toko Buku Pelita dapat potongan 20% untuk novel pilihan
Gratis ongkir tanpa minimum belanja khusus akhir pekan ini
Laundry Bersih buka cabang baru, cuci 5kg bayar 4kg
Voucher makan 15 ribu untuk pembelian minimal 50 ribu di Warung Nusantara
Early bird seminar teknologi 75.000, daftar di seminar-kampus.example
Beli paket ayam geprek gratis es teh setiap hari Selasa
Cashback 10% bayar pakai dompet digital di kantin kampus
Kursus bahasa Inggris buka kelas baru, diskon pendaftaran 30%
Akhir tahun hemat, semua elektronik potongan hingga 40%
Servis motor gratis cek rem untuk 50 pelanggan pertama di Bengkel Jaya
Tiket konser presale dibuka Jumat pukul 10, kuota terbatas
Print dan jilid skripsi murah, mulai 150 perak per lembar
Menu baru boba gula aren, perkenalan cuma 12 ribu
Gym Sehat promo mahasiswa 120 ribu per bulan, tunjukkan KTM
Belanja 100 ribu dapat 1 kupon undian di toko kami, info di kasir
Hosting pelajar mulai 10 ribu per bulan, kode promo BELAJAR
Optik Terang: beli frame gratis lensa selama bulan Desember
Paket nelpon sepuasnya 7 hari Rp20.000, ketik *500#
Diskon ulang tahun toko, semua tas turun harga 25%
Pre-order kue Natal sudah dibuka, pesan sebelum 18 Desember
Streaming film paket pelajar 29 ribu per bulan, coba sekarang
Pangkas rambut 20 ribu setiap Senin sampai Kamis
Bimbel intensif UTBK, potongan 500 ribu untuk pendaftar bulan ini
Tukar poin member dengan tumbler eksklusif di gerai terdekat
Promo isi pulsa 100 ribu bonus kuota 2GB
Sewa kamera harian diskon 15% untuk mahasiswa
Apotek Sehat: vitamin C beli 1 gratis 1 selama persediaan ada
Roti hangat diskon 30% setelah jam 8 malam
Daftar workshop desain gratis, kursi hanya untuk 40 orang
Travel Danau Indah paket liburan mulai 350 ribu per orang
Thrift store restock jaket vintage, harga mulai 45 ribu
Bayar tagihan lewat aplikasi kami dapat cashback 5 ribu
Pameran komputer: laptop bonus mouse dan tas
Sarapan hemat 10 ribu sudah dapat nasi dan telur
Langganan koran digital diskon 60% tiga bulan pertama
Katering kos mingguan 100 ribu, gratis antar area kampus
Cuci sepatu premium hanya 25 ribu minggu ini
Toko Alat Tulis Maju promo semester baru, buku isi 10 hemat 8 ribu
Open recruitment relawan festival, benefit sertifikat dan konsumsi
Pizza ukuran besar harga sedang setiap Rabu
Skincare lokal bundling hemat 85 ribu, cek katalog.example
Jangan lewatkan midnight sale, potongan tambahan 10% pakai kartu member
Isi ulang galon antar gratis minimal 2 galon
Kelas memasak akhir pekan 150 ribu sudah termasuk bahan
Kuota malam 10GB cuma 15 ribu, berlaku jam 00 sampai 06
Furnitur kos murah, kasur dan lemari paket 900 ribu
Parkir gratis 2 jam untuk belanja di atas 75 ribu
Promo studio foto wisuda, 5 orang 250 ribu
Es krim beli 2 hemat 5 ribu di minimarket kami
Unduh aplikasi toko kami dan dapat voucher pengguna baru 25 ribu
Kopi literan diskon 10 ribu, pesan lewat WA toko 081200000007
Festival kuliner Sabtu ini, tiket masuk 5 ribu
Rental PS promo 3 jam bayar 2 jam
Klinik gigi diskon scaling 20% untuk pelajar
Sepeda listrik cicilan ringan, kunjungi showroom kami
Hanya hari ini, minyak goreng 2 liter harga spesial di Swalayan Murni"""

rows = []
for label, blok in (("normal", NORMAL), ("penipuan", PENIPUAN), ("promo", PROMO)):
    rows += [(t.strip(), label) for t in blok.split("\n") if t.strip()]

assert len({t for t, _ in rows}) == len(rows), "ada pesan duplikat"
with open("dataset_pesan.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["teks", "label"])
    w.writerows(rows)
print(len(rows), "pesan disimpan")
