from django.db import migrations

RENAME = {"Wader": "Wader Goreng", "Tawes": "Tawes Goreng", "Jambal": "Jambal Goreng", "Udang": "Udang Goreng"}
URUTAN = {"Nila Goreng": 0, "Nila Bakar": 1, "Jambal Goreng": 2, "Jambal Bakar": 3,
          "Wader Goreng": 4, "Tawes Goreng": 5, "Baby Crab Goreng": 6}
DESK = {"Wader Goreng": "Ikan wader, digoreng.", "Tawes Goreng": "Ikan tawes, digoreng.",
        "Jambal Goreng": "Ikan jambal, digoreng.", "Udang Goreng": "Udang, digoreng."}
CERITA_LAMA = ("Warung Makan & Lesehan Ayem adalah usaha keluarga yang menyajikan nila bakar, nila goreng, wader, "
               "tawes, udang, jambal, soto, bakso, rames, dan aneka lauk rumahan.\n\nPengunjung bisa makan dengan duduk lesehan.")
CERITA_BARU = ("Warung Makan & Lesehan Ayem adalah usaha keluarga yang menyajikan nila goreng dan bakar, jambal goreng "
               "dan bakar, udang, wader, tawes, baby crab goreng, soto, bakso, rames, dan aneka lauk rumahan.\n\n"
               "Pengunjung bisa makan dengan duduk lesehan.")


def maju(apps, schema_editor):
    Menu = apps.get_model("menu", "Menu")
    Info = apps.get_model("menu", "InfoWarung")
    for lama, baru in RENAME.items():
        for m in Menu.objects.filter(nama=lama):
            if not Menu.objects.filter(nama=baru, kategori=m.kategori).exists():
                m.nama = baru
                if m.deskripsi in ("", lama + ".", "Ikan wader goreng.", "Ikan tawes.", "Ikan jambal."):
                    m.deskripsi = DESK[baru]
                m.save()
    for nama, u in URUTAN.items():
        Menu.objects.filter(nama=nama).update(urutan=u)
    for i in Info.objects.all():
        if i.jam_buka == "07.00–20.00":
            i.jam_buka = "07.00–19.00"
        if i.cerita == CERITA_LAMA:
            i.cerita = CERITA_BARU
        i.save()


class Migration(migrations.Migration):
    dependencies = [("menu", "0004_info_tambahan")]
    operations = [migrations.RunPython(maju, migrations.RunPython.noop)]
