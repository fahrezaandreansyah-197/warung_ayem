# Panduan deploy: Vercel + Neon + Cloudinary

Tujuan: website tayang di alamat `https://nama-project.vercel.app`, data menu di Neon (database), foto unggahan di Cloudinary. Semuanya paket gratis.

Kenapa butuh tiga layanan: Vercel hanya menjalankan kode, filesystem-nya tidak bisa menyimpan. Jadi data harus di database luar (Neon) dan foto di penyimpanan luar (Cloudinary).

## Yang disiapkan lebih dulu
- Kode sudah di GitHub (repo `warung_ayem`) dan berisi `vercel.json`, `requirements.txt`, `.python-version`.
- Akun GitHub dipakai untuk masuk ke ketiga layanan (Sign in with GitHub), jadi tidak perlu daftar terpisah.

## 1. Neon (database)
1. Buka https://neon.com, masuk dengan GitHub, **Create project** (nama bebas, region terdekat: Singapore).
2. Di halaman project, klik **Connect**. Pilih branch `main`, database `neondb`, dan **matikan** opsi "Connection pooling" kalau ada (lebih sederhana).
3. Salin **connection string** berbentuk `postgresql://USER:PASSWORD@HOST/neondb?sslmode=require`. Simpan sementara di Notepad. Jangan ditempel ke chat, GitHub, atau file di project.

## 2. Cloudinary (foto)
1. Buka https://cloudinary.com, daftar gratis.
2. Masuk ke **Dashboard** > **Go to API Keys** (atau Settings > API Keys).
3. Salin **API Environment variable** berbentuk `cloudinary://API_KEY:API_SECRET@CLOUD_NAME`. Simpan di Notepad.

## 3. Vercel (hosting)
1. Buka https://vercel.com, masuk dengan GitHub.
2. **Add New > Project**, pilih repo `warung_ayem`, **Import**.
3. Framework Preset biarkan otomatis (Django). Jangan mengubah Build Command atau Output Directory.
4. Buka bagian **Environment Variables**, tambahkan tiga ini sebelum menekan Deploy:

| Name | Value |
|---|---|
| `DATABASE_URL` | connection string dari Neon |
| `CLOUDINARY_URL` | API Environment variable dari Cloudinary |
| `DJANGO_SECRET_KEY` | string acak panjang, buat dengan perintah di bawah |

   Membuat `DJANGO_SECRET_KEY` (PowerShell):

       python -c "import secrets;print(secrets.token_urlsafe(50))"

5. Klik **Deploy**. Kalau tampil error database, itu wajar sebelum langkah 4.

## 4. Mengisi database sekali (dari komputer)
Database di Neon masih kosong, jadi tabelnya dibuat dari komputer sendiri. Di PowerShell, di folder project (venv aktif):

    $env:DATABASE_URL="<connection string Neon>"
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py isi_data_contoh

`createsuperuser` menanyakan nama pengguna dan sandi admin yang kamu pilih sendiri. Perintah tadi hanya berlaku di jendela PowerShell itu; tutup jendela setelah selesai.

## 5. Tayang
Di Vercel buka tab **Deployments**, titik tiga di deployment terbaru, **Redeploy**. Setelah selesai:
- Website: `https://nama-project.vercel.app`
- Admin: `https://nama-project.vercel.app/admin/`
- Coba unggah satu foto menu di admin. Kalau fotonya muncul, Cloudinary sudah bekerja.

## Setiap ada perubahan kode
`git add -A`, `git commit`, `git push`. Vercel otomatis deploy ulang. Kalau ada migrasi baru, jalankan lagi `python manage.py migrate` dengan `DATABASE_URL` Neon seperti langkah 4.

## Domain sendiri (opsional, nanti)
Tambahkan domain di Vercel (Settings > Domains), lalu isi dua variabel baru: `DJANGO_ALLOWED_HOSTS` = `domainanda.com` dan `DJANGO_CSRF_ORIGINS` = `https://domainanda.com`, lalu Redeploy.

## Kalau ada masalah
| Gejala | Penyebab dan solusi |
|---|---|
| Halaman error 500 | Buka Vercel > Logs. Biasanya `DATABASE_URL` salah atau langkah 4 belum dilakukan. |
| "Isi environment variable DJANGO_SECRET_KEY" | Variabel belum diisi atau belum Redeploy. |
| Admin: "CSRF verification failed" | Buka lewat `https://` dan alamat `.vercel.app` yang benar, atau isi `DJANGO_CSRF_ORIGINS` untuk domain sendiri. |
| Foto hilang atau tidak muncul | `CLOUDINARY_URL` belum diisi atau salah salin. Pastikan tanpa spasi dan tanda kutip. |
| `pip install` gagal di psycopg (Python 3.14) | Pakai Python 3.12 untuk langkah 4, atau jalankan `pip install --upgrade "psycopg[binary]"`. |
| CSS admin berantakan | Redeploy. Vercel menjalankan `collectstatic` saat build. |

## Keamanan
Connection string Neon, API secret Cloudinary, dan `DJANGO_SECRET_KEY` hanya boleh ada di dashboard Vercel dan di Notepad/PowerShell milikmu. Jangan di-commit ke GitHub. Kalau pernah bocor, buat ulang (reset password di Neon, regenerate API secret di Cloudinary).
