from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import InfoWarung, Kategori, Menu


class SitusTest(TestCase):
    def setUp(self):
        call_command("isi_data_contoh", verbosity=0)

    def test_empat_halaman_paket_growth(self):
        # Paket Growth: maksimal 5 halaman. Situs ini memakai 4.
        for nama in ["beranda", "menu", "tentang", "lokasi"]:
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
        Menu.objects.filter(nama="Wader").update(tersedia=False)
        r = self.client.get(reverse("menu"))
        self.assertContains(r, "Habis")

    def test_maps_embed_atau_tombol(self):
        r = self.client.get(reverse("lokasi"))
        self.assertContains(r, "Buka di Google Maps")
        self.assertContains(r, "Peta belum disematkan")
        info = InfoWarung.ambil()
        info.maps_embed = "https://www.google.com/maps/embed?pb=contoh"
        info.save()
        self.assertContains(self.client.get(reverse("lokasi")), "<iframe")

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
        self.assertContains(self.client.get("/admin/"), "Warung Ayem")
