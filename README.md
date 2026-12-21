# Warung Ayem

Website Warung Makan & Lesehan Ayem (dekat Waduk Gajah Mungkur, Wonogiri). Dibuat dengan Django, admin memakai django-jazzmin. Contoh paket Growth UMKM GoDigital.

**Lihat website:** https://warung-ayem.vercel.app/
**Kode:** https://github.com/fahrezaandreansyah-197/warung_ayem

## Tampilan

![Beranda Warung Ayem](docs/beranda.png)

<img src="docs/menu-hp.png" alt="Halaman menu di HP" width="320">

Palet dari logo: hijau dominan, krem, emas, dan merah sambal. Logo ada di `menu/static/menu/img/`. Ilustrasi menu ada di `menu/static/menu/img/menu/`. Kalau menu diberi foto asli lewat admin, foto itu yang tampil.

## Fitur
- Empat halaman: Beranda, Menu, Tentang, Hubungi.
- Menu dari database, dengan pilihan ukuran dan jumlah. Total harga muncul otomatis.
- Tombol Pesan membuka WhatsApp dengan pesan berisi menu, ukuran, jumlah, dan estimasi harga.
- Peta Google tersemat dan tombol Buka di Google Maps.
- Admin di `/admin/` untuk mengubah menu, harga, foto, dan info warung.

## Kesesuaian dengan paket Growth (Rp1.499.000, harga simulasi)
| Ketentuan Growth | Di project ini |
|---|---|
| Profil + katalog produk | Beranda, Tentang, Menu (katalog dari database) |
| Maksimal 5 halaman | 4 halaman: Beranda, Menu, Tentang, Hubungi |
| Integrasi WhatsApp | Tombol Pesan per menu + tombol WhatsApp mengambang |
| Integrasi Google Maps | Peta tersemat (iframe) + tombol Buka di Google Maps |

Keranjang belanja sengaja tidak ada: itu fitur level Professional.

## Menjalankan
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py isi_data_contoh      # data CONTOH, ganti sebelum live
    python manage.py createsuperuser
    python manage.py runserver
Admin: http://127.0.0.1:8000/admin/

## Sebelum dipakai sungguhan
1. Admin > Info warung: ganti nomor WhatsApp (bawaan 6281200000000 hanyalah placeholder), isi jam buka.
2. Peta: sudah tampil otomatis dari alamat. Untuk titik yang tepat, di Google Maps buka lokasi warung > Bagikan > Sematkan peta > salin isi `src="..."` ke kolom Maps embed. Tempel juga tautan Maps di kolom Maps url.
3. Admin > Menu: ganti harga dan deskripsi contoh dengan yang asli, unggah foto makanan milik sendiri.
4. Foto: foto di beranda sementara memakai tangkapan Google Street View (dengan keterangan kreditnya). Ganti dengan foto sendiri lewat admin (Info warung > foto_warung) kalau sudah ada.
5. Foto pemilik di halaman Tentang bersifat opsional; pasang hanya dengan persetujuan yang bersangkutan, dan tulis cerita yang benar saja.
6. Produksi: set DJANGO_DEBUG=0, DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS, lalu `collectstatic`.

Tes: `python manage.py test`

## Deploy ke Vercel (+ Neon + Cloudinary)
Website ini jalan di Vercel. Database di Neon (Postgres), foto unggahan di Cloudinary. Semuanya paket gratis.

Tiga environment variable di Vercel:

| Nama | Isi |
|---|---|
| `DATABASE_URL` | connection string Neon (`postgresql://...`) |
| `CLOUDINARY_URL` | `cloudinary://...` dari dashboard Cloudinary |
| `DJANGO_SECRET_KEY` | string acak, buat dengan `python -c "import secrets;print(secrets.token_urlsafe(50))"` |

Mengisi database sekali dari komputer (PowerShell):

    $env:DATABASE_URL="<connection string Neon>"
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py isi_data_contoh

Setiap `git push` ke `main`, Vercel otomatis deploy ulang. Kalau ada migrasi baru, jalankan `migrate` lagi dengan `DATABASE_URL` Neon.

Connection string, secret Cloudinary, dan secret key jangan pernah di-commit ke GitHub.
