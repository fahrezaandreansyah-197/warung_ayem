from django.shortcuts import render

from .models import InfoWarung, Kategori, Menu


def beranda(request):
    info = InfoWarung.ambil()
    kategori = [{"id": "semua", "label": "Semua"}]
    kategori += [{"id": k.kode, "label": k.nama} for k in Kategori.objects.all()]
    items = [m.as_dict() for m in Menu.objects.select_related("kategori")]
    return render(request, "menu/index.html", {
        "info": info,
        "kategori": kategori,
        "items": items,
    })
