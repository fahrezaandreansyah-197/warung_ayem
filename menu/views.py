from django.shortcuts import render

from .models import InfoWarung, Kategori, Menu


def _info():
    return InfoWarung.ambil()


def beranda(request):
    info = _info()
    andalan = Menu.objects.select_related("kategori").filter(tersedia=True).exclude(label="")[:4]
    if not andalan:
        andalan = Menu.objects.select_related("kategori").filter(tersedia=True)[:4]
    return render(request, "menu/beranda.html", {
        "andalan": [(m, info.wa_url(f"Halo {info.nama_pendek}, saya mau pesan {m.nama}.")) for m in andalan],
        "jumlah_menu": Menu.objects.filter(tersedia=True).count(),
    })


def daftar_menu(request):
    info = _info()
    kategori = Kategori.objects.prefetch_related("menu")
    daftar = []
    for k in kategori:
        items = [(m, info.wa_url(f"Halo {info.nama_pendek}, saya mau pesan {m.nama}."))
                 for m in k.menu.all()]
        if items:
            daftar.append((k, items))
    return render(request, "menu/menu.html", {"daftar": daftar})


def tentang(request):
    return render(request, "menu/tentang.html")


def lokasi(request):
    return render(request, "menu/lokasi.html")
