from django.core.management.base import BaseCommand

from menu.models import InfoWarung, Kategori, Menu

KATEGORI = [("Ikan", "ikan"), ("Udang", "udang"), ("Soto dan bakso", "soto"), ("Nasi dan rames", "nasi"), ("Minuman", "minum")]

# Daftar menu mengacu pada spanduk warung (nila bakar, nila goreng, wader, tawes, udang, jambal, soto, bakso, rames).
# Harga, deskripsi, dan minuman adalah CONTOH, ganti lewat halaman admin sebelum website dipakai sungguhan.
# (kategori, nama, deskripsi, harga, satuan, ikon, label)
MENU = [
    ("ikan", "Nila Bakar", "Ikan nila segar, dibakar.", 35000, "ekor", "fish", "Andalan"),
    ("ikan", "Nila Goreng", "Ikan nila segar, digoreng.", 32000, "ekor", "fish", ""),
    ("ikan", "Wader", "Ikan wader goreng.", 18000, "porsi", "fish", "Favorit"),
    ("ikan", "Tawes", "Ikan tawes.", 25000, "ekor", "fish", ""),
    ("ikan", "Jambal", "Ikan jambal.", 15000, "porsi", "fish", ""),
    ("udang", "Udang", "Udang.", 30000, "porsi", "shrimp", "Andalan"),
    ("soto", "Soto", "Soto hangat.", 15000, "mangkuk", "bowl", ""),
    ("soto", "Bakso", "Bakso kuah.", 12000, "mangkuk", "bowl", ""),
    ("nasi", "Rames", "Nasi dengan aneka lauk.", 12000, "porsi", "leaf", ""),
    ("nasi", "Nasi Putih", "Nasi putih.", 5000, "porsi", "leaf", ""),
    ("minum", "Es Teh", "Teh manis dingin.", 4000, "gelas", "glass", ""),
    ("minum", "Teh Panas", "Teh hangat.", 3000, "gelas", "glass", ""),
]

CERITA = (
    "Warung Makan & Lesehan Ayem adalah usaha keluarga yang menyajikan nila bakar, nila goreng, wader, "
    "tawes, udang, jambal, soto, bakso, rames, dan aneka lauk rumahan.\n\n"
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
        if options.get("verbosity", 1) > 0:
            self.stdout.write(self.style.SUCCESS(f"Selesai. {baru} menu baru ditambahkan (harga contoh)."))
