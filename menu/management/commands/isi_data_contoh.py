from django.core.management.base import BaseCommand

from menu.models import InfoWarung, Kategori, Menu

KATEGORI = [("Ikan", "ikan"), ("Udang", "udang"), ("Soto", "soto"), ("Pelengkap", "lain"), ("Minuman", "minum")]

# (kategori, nama, deskripsi, harga, satuan, ikon, label)
MENU = [
    ("ikan", "Nila Bakar", "Nila segar dari waduk, dibakar bumbu kecap, sambal terasi terpisah.", 35000, "ekor", "fish", "Andalan"),
    ("ikan", "Nila Goreng", "Digoreng garing, kulit renyah, daging tetap lembut.", 32000, "ekor", "fish", ""),
    ("ikan", "Wader Goreng", "Ikan kecil goreng kering, cocok dimakan bersama nasi hangat.", 18000, "porsi", "fish", "Favorit"),
    ("udang", "Udang Bakar", "Udang dibakar dengan bumbu bawang dan mentega.", 30000, "porsi", "shrimp", ""),
    ("udang", "Udang Goreng", "Udang goreng tepung, disajikan dengan saus sambal.", 28000, "porsi", "shrimp", ""),
    ("soto", "Soto Ayam", "Kuah bening gurih, suwiran ayam, soun, telur, dan sambal.", 15000, "mangkuk", "bowl", ""),
    ("soto", "Soto Daging", "Kuah kaldu sapi dengan irisan daging empuk dan bawang goreng.", 22000, "mangkuk", "bowl", ""),
    ("lain", "Nasi Putih", "Nasi hangat dari dandang.", 5000, "porsi", "leaf", ""),
    ("lain", "Lalapan dan Sambal", "Timun, kemangi, kol, dan sambal terasi.", 5000, "porsi", "leaf", ""),
    ("lain", "Tempe Mendoan", "Setengah matang, tiga potong, dengan sambal kecap.", 8000, "porsi", "leaf", ""),
    ("minum", "Es Teh", "Teh seduh manis, dingin.", 4000, "gelas", "glass", ""),
    ("minum", "Teh Panas", "Teh tawar atau manis, tanyakan ke penjual.", 3000, "gelas", "glass", ""),
    ("minum", "Es Jeruk", "Jeruk peras segar.", 6000, "gelas", "glass", ""),
    ("minum", "Wedang Jahe", "Jahe bakar, gula aren, hangat untuk sore berangin.", 5000, "gelas", "glass", ""),
]


class Command(BaseCommand):
    help = "Isi data contoh (kategori, menu, info warung). Aman dijalankan ulang."

    def handle(self, *args, **options):
        InfoWarung.ambil()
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
        self.stdout.write(self.style.SUCCESS(f"Selesai. {baru} menu baru ditambahkan (harga contoh)."))
