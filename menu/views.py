from django.shortcuts import render

from .models import InfoWarung, Kategori, Menu


def _info():
    return InfoWarung.ambil()


def _siapkan(m, info):
    """Kembalikan (menu, tautan WA). Menu per berat dapat daftar pilihan ukuran, masing-masing dengan tautan WA sendiri."""
    m.pilihan = [
        (u.label, u.harga, info.wa_url(f"Halo {info.nama_pendek}, saya mau pesan {m.nama} {u.label}."))
        for u in m.ukuran.all()
    ]
    return m, info.wa_url(f"Halo {info.nama_pendek}, saya mau pesan {m.nama}.")


def beranda(request):
    info = _info()
    andalan = Menu.objects.select_related("kategori").prefetch_related("ukuran").filter(tersedia=True).exclude(label="")[:4]
    if not andalan:
        andalan = Menu.objects.select_related("kategori").prefetch_related("ukuran").filter(tersedia=True)[:4]
    return render(request, "menu/beranda.html", {
        "andalan": [_siapkan(m, info) for m in andalan],
        "jumlah_menu": Menu.objects.filter(tersedia=True).count(),
    })


def daftar_menu(request):
    info = _info()
    kategori = Kategori.objects.prefetch_related("menu__ukuran")
    daftar = []
    for k in kategori:
        items = [_siapkan(m, info) for m in k.menu.all()]
        if items:
            daftar.append((k, items))
    return render(request, "menu/menu.html", {"daftar": daftar})


def tentang(request):
    return render(request, "menu/tentang.html", {"kategori": Kategori.objects.filter(menu__isnull=False).distinct()})


def hubungi(request):
    return render(request, "menu/hubungi.html")
