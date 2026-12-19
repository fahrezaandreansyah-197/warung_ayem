# Warung Ayem (Django)

Website warung makan tepi Waduk Gajah Mungkur, Wonogiri. Menu, harga, dan info warung dikelola lewat halaman admin Django, jadi pemilik tidak perlu mengubah kode.

Proyek contoh dari **UMKM GoDigital**. Harga, jam buka, alamat, dan nomor WhatsApp bawaan adalah data contoh.

## Fitur
- Halaman depan: menu per kategori, keranjang pesanan, tombol kirim pesanan lewat WhatsApp, denah lokasi.
- Admin (`/admin/`): tambah dan ubah menu, ubah harga dan tandai menu habis langsung dari daftar, ubah jam buka dan nomor WhatsApp.
- Tampilan responsif untuk HP, termasuk admin.

## Menjalankan di komputer
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py isi_data_contoh  # opsional, mengisi menu contoh
python manage.py createsuperuser  # akun admin
python manage.py runserver
```
Buka http://127.0.0.1:8000/ dan http://127.0.0.1:8000/admin/.

## Tes
```bash
python manage.py test
```

## Struktur
- `menu/models.py` — `Kategori`, `Menu`, `InfoWarung` (satu baris).
- `menu/admin.py` — pengaturan admin (daftar yang bisa diedit langsung).
- `menu/templates/menu/index.html` — halaman depan; data menu dikirim dari database.
- `menu/management/commands/isi_data_contoh.py` — data awal.

## Sebelum dipakai sungguhan
Atur lewat environment variable: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, `DJANGO_ALLOWED_HOSTS=domainanda.com`. Jalankan `python manage.py collectstatic`. Untuk produksi, sajikan file statis dengan WhiteNoise atau web server, dan pertimbangkan database selain SQLite.
