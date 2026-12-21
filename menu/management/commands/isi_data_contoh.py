from django.core.management.base import BaseCommand

from menu.models import InfoWarung, Kategori, Menu

KATEGORI = [("Ikan", "ikan"), ("Udang", "udang"), ("Soto dan bakso", "soto"), ("Nasi dan rames", "nasi"), ("Minuman", "minum")]

# Daftar menu mengacu pada daftar dari pemilik warung dan spanduk warung.
# Harga, deskripsi, dan minuman adalah CONTOH, ganti lewat halaman admin sebelum website dipakai sungguhan.
# (kategori, nama, deskripsi, harga, satuan, ikon, label)
MENU = [
    ("ikan", "Nila Goreng", "Ikan nila segar, digoreng.", 32000, "ekor", "nila_goreng", ""),
    ("ikan", "Nila Bakar", "Ikan nila segar, dibakar.", 35000, "ekor", "nila_bakar", "Andalan"),
    ("ikan", "Jambal Goreng", "Ikan jambal, digoreng.", 15000, "porsi", "jambal", ""),
    ("ikan", "Jambal Bakar", "Ikan jambal, dibakar.", 18000, "porsi", "jambal_bakar", ""),
    ("ikan", "Wader Goreng", "Ikan wader, digoreng.", 18000, "porsi", "wader", "Favorit"),
    ("ikan", "Tawes Goreng", "Ikan tawes, digoreng.", 25000, "ekor", "tawes", ""),
    ("ikan", "Baby Crab Goreng", "Baby crab, digoreng.", 20000, "porsi", "baby_crab", ""),
    ("udang", "Udang Goreng", "Udang, digoreng.", 30000, "porsi", "udang", "Andalan"),
    ("soto", "Soto", "Soto hangat.", 15000, "mangkuk", "soto", ""),
    ("soto", "Bakso", "Bakso kuah.", 12000, "mangkuk", "bakso", ""),
    ("nasi", "Rames", "Nasi dengan aneka lauk.", 12000, "porsi", "rames", ""),
    ("nasi", "Nasi Putih", "Nasi putih.", 5000, "porsi", "nasi", ""),
    ("minum", "Es Teh", "Teh manis dingin.", 4000, "gelas", "es_teh", ""),
    ("minum", "Teh Panas", "Teh hangat.", 3000, "gelas", "teh_panas", ""),
    ("minum", "Es Jeruk", "Jeruk peras dingin.", 5000, "gelas", "es_jeruk", ""),
    ("minum", "Jeruk Panas", "Jeruk peras hangat.", 5000, "gelas", "jeruk_panas", ""),
    ("minum", "Es Susu", "Susu dingin.", 6000, "gelas", "es_susu", ""),
    ("minum", "Susu Panas", "Susu hangat.", 6000, "gelas", "susu_panas", ""),
    ("minum", "Kopi", "Kopi panas.", 4000, "gelas", "kopi", ""),
    ("minum", "Es Kopi", "Kopi dingin.", 5000, "gelas", "es_kopi", ""),
]

# Pilihan ukuran untuk menu per berat. Harga CONTOH, ganti lewat admin.
UKURAN = {
    "Udang Goreng": [("1/4 kg", 35000), ("1/2 kg", 65000), ("1 kg", 120000)],
    "Wader Goreng": [("1/4 kg", 20000), ("1/2 kg", 38000), ("1 kg", 70000)],
    "Tawes Goreng": [("1/4 kg", 25000), ("1/2 kg", 45000), ("1 kg", 85000)],
    "Baby Crab Goreng": [("1/4 kg", 22000), ("1/2 kg", 40000), ("1 kg", 75000)],
}

CERITA = (
    "Warung Makan & Lesehan Ayem adalah usaha keluarga yang menyajikan nila goreng dan bakar, jambal goreng "
    "dan bakar, udang, wader, tawes, baby crab goreng, soto, bakso, rames, dan aneka lauk rumahan.\n\n"
    "Pengunjung bisa makan dengan duduk lesehan."
)


class Command(BaseCommand):
    help = "Isi data contoh (kategori, menu, info warung). Aman dijalankan ulang."

    def handle(self, *args, **options):
        info = InfoWarung.ambil()
        if not info.cerita:
            info.cerita = CERITA
        if not info.maps_url:
            info.maps_url = "https://maps.app.goo.gl/xZKopWREWBBv3LD8A"
        # Data dari tampilan Google Maps warung (alamat dan nomor). Periksa lagi sebelum live.
        if info.nomor_whatsapp == "6281200000000":
            info.nomor_whatsapp = "6285325284302"
        info.save()
        kat = {}
        for urutan, (nama, kode) in enumerate(KATEGORI):
            kat[kode], _ = Kategori.objects.get_or_create(kode=kode, defaults={"nama": nama, "urutan": urutan})
        baru = 0
        for urutan, (k, nama, desk, harga, satuan, ikon, label) in enumerate(MENU):
            _, dibuat = Menu.objects.get_or_create(
                nama=nama, kategori=kat[k],
                defaults=dict(deskripsi=desk, harga=harga, satuan=satuan, ikon=ikon, label=label, urutan=urutan),
            )
            baru += dibuat
        for nama, pilihan in UKURAN.items():
            m = Menu.objects.filter(nama=nama).first()
            if m and not m.ukuran.exists():
                for u, (label, harga) in enumerate(pilihan):
                    m.ukuran.create(label=label, harga=harga, urutan=u)
                m.harga, m.satuan = pilihan[0][1], "1/4 kg"
                m.save()
        if options.get("verbosity", 1) > 0:
            self.stdout.write(self.style.SUCCESS(f"Selesai. {baru} menu baru ditambahkan (harga contoh)."))
