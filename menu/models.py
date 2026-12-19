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
        ("fish", "Ikan"),
        ("shrimp", "Udang"),
        ("bowl", "Mangkuk (soto)"),
        ("leaf", "Daun (pelengkap)"),
        ("glass", "Gelas (minuman)"),
    ]
    nama = models.CharField(max_length=60)
    kategori = models.ForeignKey(Kategori, on_delete=models.PROTECT, related_name="menu")
    deskripsi = models.CharField(max_length=160, blank=True)
    harga = models.PositiveIntegerField(help_text="Dalam rupiah, tanpa titik. Contoh: 35000")
    satuan = models.CharField(max_length=20, default="porsi", help_text="Contoh: ekor, porsi, gelas.")
    ikon = models.CharField(max_length=10, choices=IKON, default="fish")
    label = models.CharField(max_length=20, blank=True, help_text="Opsional, contoh: Andalan, Favorit.")
    tersedia = models.BooleanField(default=True, help_text="Hilangkan centang kalau sedang habis.")
    urutan = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["kategori__urutan", "urutan", "nama"]
        verbose_name_plural = "menu"

    def __str__(self):
        return self.nama

    def as_dict(self):
        return {
            "id": f"m{self.pk}",
            "c": self.kategori.kode,
            "icon": self.ikon,
            "name": self.nama,
            "desc": self.deskripsi,
            "price": self.harga,
            "unit": self.satuan,
            "tag": self.label,
            "ready": self.tersedia,
        }


class InfoWarung(models.Model):
    """Satu baris saja: data umum warung."""
    nama = models.CharField(max_length=60, default="Warung Ayem")
    alamat = models.CharField(max_length=160, default="Tepi Waduk Gajah Mungkur")
    wilayah = models.CharField(max_length=80, default="Wonogiri, Jawa Tengah")
    jam_buka_hari_kerja = models.CharField("Jam buka Senin–Jumat", max_length=30, default="09.00–19.00")
    jam_buka_akhir_pekan = models.CharField("Jam buka Sabtu–Minggu", max_length=30, default="08.00–20.00")
    nomor_whatsapp = models.CharField(
        max_length=20, default="6281200000000",
        help_text="Format internasional tanpa + dan tanpa 0 di depan. Contoh: 6281234567890",
    )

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
