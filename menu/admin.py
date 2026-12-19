from django.contrib import admin

from .models import InfoWarung, Kategori, Menu

admin.site.site_header = "Admin Warung Ayem"
admin.site.site_title = "Admin Warung Ayem"
admin.site.index_title = "Kelola menu dan info warung"


@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ("nama", "kode", "urutan")
    list_editable = ("urutan",)
    prepopulated_fields = {"kode": ("nama",)}


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    # Harga dan status habis bisa diubah langsung dari daftar, tanpa buka satu per satu.
    list_display = ("nama", "harga", "tersedia", "kategori")
    list_editable = ("harga", "tersedia")
    list_filter = ("kategori", "tersedia")
    search_fields = ("nama", "deskripsi")
    list_per_page = 50
    actions = ["tandai_habis", "tandai_tersedia"]

    @admin.action(description="Tandai habis")
    def tandai_habis(self, request, queryset):
        queryset.update(tersedia=False)

    @admin.action(description="Tandai tersedia lagi")
    def tandai_tersedia(self, request, queryset):
        queryset.update(tersedia=True)


@admin.register(InfoWarung)
class InfoWarungAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not InfoWarung.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
