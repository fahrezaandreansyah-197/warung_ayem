from urllib.parse import quote

from django.db import models


class Kategori(models.Model):
    nama = models.CharField(max_length=40, unique=True)
    kode = models.SlugField(
        max_length=20, unique=True,
        help_text="Kode singkat tanpa spasi, contoh: ikan, udang, soto.",
    )
    urutan = models.PositiveSmallIntegerField(default=0, help_text="Angka kecil tampil lebih dulu.")

    class Meta:
        ordering = ["urutan", "nama"]
        verbose_name_plural = "kategori"

    def __str__(self):
        return self.nama


class Menu(models.Model):
    IKON = [
        ("nila_bakar", "Nila bakar"),
        ("nila_goreng", "Nila goreng"),
        ("wader", "Wader goreng"),
        ("tawes", "Tawes goreng"),
        ("jambal", "Jambal goreng"),
        ("jambal_bakar", "Jambal bakar"),
        ("baby_crab", "Baby crab goreng"),
        ("udang", "Udang goreng"),
        ("soto", "Soto"),
        ("bakso", "Bakso"),
        ("rames", "Rames"),
        ("nasi", "Nasi putih"),
        ("es_teh", "Es teh / minuman dingin"),
        ("teh_panas", "Teh panas / minuman hangat"),
        ("es_jeruk", "Es jeruk"),
        ("jeruk_panas", "Jeruk panas"),
        ("es_susu", "Es susu"),
        ("susu_panas", "Susu panas"),
        ("kopi", "Kopi panas"),
        ("es_kopi", "Es kopi"),
    ]
    nama = models.CharField(max_length=60)
    kategori = models.ForeignKey(Kategori, on_delete=models.PROTECT, related_name="menu")
    deskripsi = models.CharField(max_length=160, blank=True)
    harga = models.PositiveIntegerField(help_text="Dalam rupiah, tanpa titik. Contoh: 35000. Kalau menu punya pilihan ukuran, isi dengan harga ukuran terkecil.")
    satuan = models.CharField(max_length=20, default="porsi", help_text="Contoh: ekor, porsi, gelas.")
    foto = models.ImageField(
        upload_to="menu/", blank=True,
        help_text="Opsional. Kalau kosong, tampil ilustrasi sesuai pilihan di bawah.",
    )
    ikon = models.CharField("Ilustrasi cadangan", max_length=12, choices=IKON, default="nasi")
    label = models.CharField(max_length=20, blank=True, help_text="Opsional, contoh: Andalan, Favorit.")
    tersedia = models.BooleanField(default=True, help_text="Hilangkan centang kalau sedang habis.")
    urutan = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["kategori__urutan", "urutan", "nama"]
        verbose_name_plural = "menu"

    def __str__(self):
        return self.nama


class UkuranHarga(models.Model):
    """Pilihan ukuran dan harga untuk menu yang dijual per berat, contoh: 1/4 kg, 1/2 kg, 1 kg."""
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name="ukuran")
    label = models.CharField(max_length=20, help_text="Contoh: 1/4 kg, 1/2 kg, 1 kg.")
    harga = models.PositiveIntegerField(help_text="Dalam rupiah, tanpa titik.")
    urutan = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["urutan", "harga"]
        verbose_name = "pilihan ukuran"
        verbose_name_plural = "pilihan ukuran dan harga"

    def __str__(self):
        return f"{self.menu.nama} {self.label}"


class InfoWarung(models.Model):
    """Satu baris saja: data umum warung."""
    nama = models.CharField(max_length=60, default="Warung Makan & Lesehan Ayem")
    nama_pendek = models.CharField(max_length=30, default="Ayem", help_text="Dipakai di logo dan pesan WhatsApp.")
    slogan = models.CharField(max_length=120, default="Ikan segar, soto, dan masakan rumahan dengan tempat makan lesehan.")
    alamat = models.CharField(max_length=160, default="Jl. Raya Wonogiri No.20, Jajar, Sendang")
    wilayah = models.CharField(max_length=80, default="Kec. Wonogiri, Kabupaten Wonogiri, Jawa Tengah 57615")
    patokan = models.CharField(
        max_length=80, blank=True, default="Dekat Waduk Gajah Mungkur",
        help_text="Penanda lokasi singkat. Kosongkan kalau tidak perlu.",
    )
    jam_buka = models.CharField(
        max_length=80, blank=True, default="07.00–19.00",
        help_text="Contoh: 07.00–19.00. Kalau kosong, pengunjung diminta bertanya lewat WhatsApp.",
    )
    nomor_whatsapp = models.CharField(
        max_length=20, default="6281200000000",
        help_text="Format internasional tanpa + dan tanpa 0 di depan. Contoh: 6281234567890. GANTI dengan nomor asli.",
    )
    maps_url = models.URLField(
        "Tautan Google Maps", blank=True,
        help_text="Tautan dari tombol Bagikan di Google Maps.",
    )
    maps_embed = models.URLField(
        "Tautan embed Google Maps", blank=True, max_length=600,
        help_text=(
            "Google Maps > cari warung > Bagikan > Sematkan peta > salin alamat yang ada di dalam "
            "src=\"...\" lalu tempel di sini. Kalau kosong, peta dicari otomatis dari alamat."
        ),
    )
    cerita = models.TextField(
        "Cerita warung", blank=True,
        help_text="Isi halaman Tentang. Pisahkan paragraf dengan baris kosong.",
    )
    foto_warung = models.ImageField(upload_to="warung/", blank=True, help_text="Opsional, foto di bagian atas beranda.")
    foto_pemilik = models.ImageField(
        upload_to="warung/", blank=True,
        help_text="Opsional. Pakai foto yang diizinkan oleh orang yang difoto.",
    )
    nama_pemilik = models.CharField(max_length=120, blank=True, default="Bapak Sumarno dan Ibu Katinem")
    keterangan_foto_pemilik = models.CharField(max_length=120, blank=True, help_text="Contoh: Mbah Kakung dan Mbah Putri.")

    class Meta:
        verbose_name = "info warung"
        verbose_name_plural = "info warung"

    def __str__(self):
        return self.nama

    def save(self, *args, **kwargs):
        self.pk = 1
        kwargs["force_insert"] = False  # create() memaksa insert; baris tunggal harus ditimpa
        super().save(*args, **kwargs)

    @classmethod
    def ambil(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def nomor_tampil(self):
        n = self.nomor_whatsapp
        if n.startswith("62"):
            n = "0" + n[2:]
        return n

    @property
    def peta_embed(self):
        """Alamat embed peta: yang diisi admin, atau pencarian otomatis dari nama dan alamat."""
        if self.maps_embed:
            return self.maps_embed
        q = f"{self.nama}, {self.alamat}, {self.wilayah}"
        return f"https://www.google.com/maps?q={quote(q)}&output=embed"

    @property
    def paragraf_cerita(self):
        return [p.strip() for p in self.cerita.split("\n\n") if p.strip()]

    def wa_url(self, pesan=""):
        url = f"https://wa.me/{self.nomor_whatsapp}"
        return f"{url}?text={quote(pesan)}" if pesan else url
