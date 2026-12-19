from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import InfoWarung, Kategori, Menu


class BerandaTest(TestCase):
    def setUp(self):
        call_command("isi_data_contoh", verbosity=0)

    def test_halaman_menampilkan_menu_dari_database(self):
        r = self.client.get(reverse("beranda"))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Nila Bakar")
        self.assertContains(r, "Soto Daging")

    def test_ubah_harga_langsung_tampil(self):
        Menu.objects.filter(nama="Nila Bakar").update(harga=40000)
        r = self.client.get(reverse("beranda"))
        self.assertContains(r, "40000")

    def test_menu_habis_ditandai(self):
        Menu.objects.filter(nama="Wader Goreng").update(tersedia=False)
        r = self.client.get(reverse("beranda"))
        self.assertContains(r, '"ready": false')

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

    def test_nomor_tampil(self):
        self.assertEqual(InfoWarung(nomor_whatsapp="6281234567890").nomor_tampil, "081234567890")


class AdminTest(TestCase):
    def test_admin_butuh_login_dan_bisa_ubah_harga(self):
        call_command("isi_data_contoh", verbosity=0)
        self.assertEqual(self.client.get("/admin/menu/menu/").status_code, 302)
        User = get_user_model()
        User.objects.create_superuser("simbah", password="rahasia-uji-123")
        self.client.login(username="simbah", password="rahasia-uji-123")
        self.assertEqual(self.client.get("/admin/menu/menu/").status_code, 200)
        self.assertEqual(self.client.get("/admin/menu/menu/add/").status_code, 200)
