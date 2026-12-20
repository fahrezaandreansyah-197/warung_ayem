# Warung Ayem (contoh paket Growth, UMKM GoDigital)

Website Warung Makan & Lesehan Ayem (dekat Waduk Gajah Mungkur, Wonogiri). Tampilan memakai Django, admin memakai django-jazzmin.

## Kesesuaian dengan paket Growth (Rp1.499.000, harga simulasi)
| Ketentuan Growth | Di project ini |
|---|---|
| Profil + katalog produk | Beranda, Tentang, Menu (katalog dari database) |
| Maksimal 5 halaman | 4 halaman: Beranda, Menu, Tentang, Lokasi |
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
2. Peta: di Google Maps buka lokasi warung > Bagikan > Sematkan peta > salin isi `src="..."` ke kolom Maps embed. Tempel juga tautan Maps di kolom Maps url.
3. Admin > Menu: ganti harga dan deskripsi contoh dengan yang asli, unggah foto makanan milik sendiri.
4. Foto: pakai foto sendiri. Tangkapan layar Google Street View tidak boleh dipakai (hak cipta Google).
5. Foto pemilik di halaman Tentang bersifat opsional; pasang hanya dengan persetujuan yang bersangkutan, dan tulis cerita yang benar saja.
6. Produksi: set DJANGO_DEBUG=0, DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS, lalu `collectstatic`.

Tes: `python manage.py test`
