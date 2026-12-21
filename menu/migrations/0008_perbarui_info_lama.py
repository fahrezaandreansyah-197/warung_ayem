from django.db import migrations

ALAMAT = "Jl. Raya Wonogiri No.20, Jajar, Sendang"
WILAYAH = "Kec. Wonogiri, Kabupaten Wonogiri, Jawa Tengah 57615"


def maju(apps, schema_editor):
    Info = apps.get_model("menu", "InfoWarung")
    for i in Info.objects.all():
        if not i.jam_buka or i.jam_buka == "07.00–20.00":
            i.jam_buka = "07.00–19.00"
        # Alamat bawaan lama (belum disesuaikan dengan Google Maps) diganti; alamat yang sudah diubah pemilik dibiarkan.
        if i.wilayah == "Wonogiri, Jawa Tengah" or i.alamat.startswith("Dekat Waduk"):
            i.alamat, i.wilayah = ALAMAT, WILAYAH
        i.save()


class Migration(migrations.Migration):
    dependencies = [("menu", "0007_ikon_minuman")]
    operations = [migrations.RunPython(maju, migrations.RunPython.noop)]
