from django.contrib.auth import get_user_model
from django.conf import settings
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import InfoWarung, Kategori, Menu


class SitusTest(TestCase):
    def setUp(self):
        call_command("isi_data_contoh", verbosity=0)

    def test_empat_halaman_paket_growth(self):
        # Paket Growth: maksimal 5 halaman. Situs ini memakai 4.
        for nama in ["beranda", "menu", "tentang", "hubungi"]:
            r = self.client.get(reverse(nama))
            self.assertEqual(r.status_code, 200, nama)

    def test_menu_dari_database_dan_tombol_wa(self):
        r = self.client.get(reverse("menu"))
        self.assertContains(r, "Nila Bakar")
        self.assertContains(r, "https://wa.me/")
        self.assertContains(r, "Nila%20Bakar")

    def test_tidak_ada_keranjang(self):
        # Keranjang pesanan termasuk fitur paket Professional, bukan Growth.
        r = self.client.get(reverse("menu"))
        self.assertNotContains(r, "Keranjang")

    def test_harga_berubah_langsung_tampil(self):
        Menu.objects.filter(nama="Nila Bakar").update(harga=40000)
        self.assertContains(self.client.get(reverse("menu")), "40.000")

    def test_menu_habis_tidak_bisa_dipesan(self):
        Menu.objects.filter(nama="Wader Goreng").update(tersedia=False)
        r = self.client.get(reverse("menu"))
        self.assertContains(r, "Habis")

    def test_navbar_hubungi_bukan_lokasi(self):
        r = self.client.get(reverse("beranda"))
        self.assertContains(r, ">Hubungi<")
        self.assertNotContains(r, ">Lokasi<")

    def test_jam_buka_dan_alamat(self):
        r = self.client.get(reverse("hubungi"))
        self.assertContains(r, "07.00–19.00")
        self.assertContains(r, "Jl. Raya Wonogiri No.20")
        self.assertContains(r, "Buka di Google Maps")

    def test_peta_otomatis_dan_embed_admin(self):
        info = InfoWarung.ambil()
        self.assertIn("output=embed", info.peta_embed)
        for nama in ["beranda", "hubungi"]:  # footer juga memuat peta
            self.assertContains(self.client.get(reverse(nama)), "<iframe")
        info.maps_embed = "https://www.google.com/maps/embed?pb=contoh"
        info.save()
        self.assertContains(self.client.get(reverse("hubungi")), "maps/embed?pb=contoh")

    def test_menu_lengkap_dan_tombol_wa_tidak_berlebihan(self):
        for nama in ["Nila Goreng", "Nila Bakar", "Jambal Goreng", "Jambal Bakar", "Udang Goreng",
                     "Wader Goreng", "Tawes Goreng", "Baby Crab Goreng"]:
            self.assertTrue(Menu.objects.filter(nama=nama).exists(), nama)
        r = self.client.get(reverse("beranda"))
        self.assertNotContains(r, "Pesan sekarang")
        self.assertContains(r, "Makan enak,")
        self.assertContains(r, "Dekat Waduk Gajah Mungkur")

    def test_pilihan_ukuran_harga(self):
        m = Menu.objects.get(nama="Udang Goreng")
        self.assertEqual([u.label for u in m.ukuran.all()], ["1/4 kg", "1/2 kg", "1 kg"])
        r = self.client.get(reverse("menu"))
        self.assertContains(r, 'data-harga="65000"')
        self.assertContains(r, 'data-ukuran="1/2 kg"')
        self.assertContains(r, "Udang%20Goreng%201/4%20kg")  # tautan awal tanpa JavaScript
        # menu tanpa ukuran tidak punya pemilih
        self.assertEqual(Menu.objects.get(nama="Soto").ukuran.count(), 0)

    def test_hero_pakai_foto_tampak_depan(self):
        r = self.client.get(reverse("beranda"))
        self.assertContains(r, "warung-depan.jpg")
        self.assertContains(r, "Foto: Google Street View")

    def test_jumlah_dan_data_pesan_lengkap(self):
        r = self.client.get(reverse("menu"))
        self.assertContains(r, 'class="q-plus"')
        self.assertContains(r, 'class="q-min"')
        self.assertContains(r, 'data-wa="https://wa.me/')
        self.assertContains(r, 'data-nama="Nila Bakar"')

    def test_minuman_lengkap(self):
        for nama in ["Es Teh", "Teh Panas", "Es Jeruk", "Jeruk Panas", "Es Susu", "Susu Panas", "Kopi", "Es Kopi"]:
            self.assertTrue(Menu.objects.filter(nama=nama, kategori__kode="minum").exists(), nama)

    def test_pemilik_di_tentang(self):
        r = self.client.get(reverse("tentang"))
        self.assertContains(r, "Bapak Sumarno dan Ibu Katinem")

    def test_logo_dan_ilustrasi_menu(self):
        r = self.client.get(reverse("menu"))
        self.assertContains(r, "logo-ayem-horizontal.svg")
        self.assertContains(r, "menu/img/menu/nila_bakar.svg")
        for m in Menu.objects.all():
            self.assertTrue((settings.BASE_DIR / "menu/static/menu/img/menu" / f"{m.ikon}.svg").exists(), m.ikon)

    def test_seed_aman_dijalankan_ulang(self):
        jumlah = Menu.objects.count()
        call_command("isi_data_contoh", verbosity=0)
        self.assertEqual(Menu.objects.count(), jumlah)
        self.assertEqual(Kategori.objects.count(), 5)


class InfoWarungTest(TestCase):
    def test_hanya_satu_baris(self):
        InfoWarung.objects.create(nama="A")
        InfoWarung.objects.create(nama="B")
        self.assertEqual(InfoWarung.objects.count(), 1)

    def test_nomor_tampil_dan_wa_url(self):
        info = InfoWarung(nomor_whatsapp="6281234567890")
        self.assertEqual(info.nomor_tampil, "081234567890")
        self.assertTrue(info.wa_url("Halo dunia").endswith("?text=Halo%20dunia"))


class AdminTest(TestCase):
    def test_admin_jazzmin_butuh_login_dan_bisa_dibuka(self):
        call_command("isi_data_contoh", verbosity=0)
        self.assertEqual(self.client.get("/admin/menu/menu/").status_code, 302)
        get_user_model().objects.create_superuser("simbah", password="rahasia-uji-123")
        self.client.login(username="simbah", password="rahasia-uji-123")
        for url in ["/admin/", "/admin/menu/menu/", "/admin/menu/menu/add/", "/admin/menu/infowarung/1/change/"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)
        self.assertContains(self.client.get("/admin/"), "logo-ayem-icon.svg")
