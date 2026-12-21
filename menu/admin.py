from django.contrib import admin
from django.templatetags.static import static
from django.utils.html import format_html

from .models import InfoWarung, Kategori, Menu, UkuranHarga


@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ("nama", "kode", "urutan")
    list_editable = ("urutan",)
    prepopulated_fields = {"kode": ("nama",)}


class UkuranInline(admin.TabularInline):
    model = UkuranHarga
    extra = 0
    verbose_name_plural = "Pilihan ukuran dan harga (opsional, untuk menu per berat)"


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    # Harga dan status habis bisa diubah langsung dari daftar, tanpa membuka satu per satu.
    list_display = ("nama", "harga", "tersedia", "kategori", "pratinjau")
    list_editable = ("harga", "tersedia")
    list_filter = ("kategori", "tersedia")
    inlines = [UkuranInline]
    search_fields = ("nama", "deskripsi")
    list_per_page = 50
    actions = ["tandai_habis", "tandai_tersedia"]

    @admin.display(description="Gambar")
    def pratinjau(self, obj):
        if obj.foto:
            return format_html('<img src="{}" alt="" style="height:36px;border-radius:6px">', obj.foto.url)
        return format_html(
            '<img src="{}" alt="" style="height:36px">',
            static(f"menu/img/menu/{obj.ikon}.svg"),
        )

    @admin.action(description="Tandai habis")
    def tandai_habis(self, request, queryset):
        queryset.update(tersedia=False)

    @admin.action(description="Tandai tersedia lagi")
    def tandai_tersedia(self, request, queryset):
        queryset.update(tersedia=True)


@admin.register(InfoWarung)
class InfoWarungAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Identitas", {"fields": ("nama", "nama_pendek", "slogan")}),
        ("Kontak dan jam buka", {"fields": ("nomor_whatsapp", "jam_buka")}),
        ("Lokasi", {"fields": ("alamat", "wilayah", "patokan", "maps_url", "maps_embed")}),
        ("Tentang warung", {"fields": ("cerita", "foto_warung", "nama_pemilik", "foto_pemilik", "keterangan_foto_pemilik")}),
    )

    def has_add_permission(self, request):
        return not InfoWarung.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
