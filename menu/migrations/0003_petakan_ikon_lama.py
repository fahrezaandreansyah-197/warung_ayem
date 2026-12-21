from django.db import migrations

PETA = {
    "nila bakar": "nila_bakar", "nila goreng": "nila_goreng", "wader": "wader", "tawes": "tawes",
    "jambal": "jambal", "udang": "udang", "soto": "soto", "bakso": "bakso", "rames": "rames",
    "nasi putih": "nasi", "es teh": "es_teh", "teh panas": "teh_panas",
}
LAMA = {"fish": "nila_bakar", "shrimp": "udang", "bowl": "soto", "leaf": "nasi", "glass": "es_teh"}


def ubah_ikon(apps, schema_editor):
    Menu = apps.get_model("menu", "Menu")
    for m in Menu.objects.all():
        baru = PETA.get(m.nama.strip().lower()) or LAMA.get(m.ikon)
        if baru and baru != m.ikon:
            m.ikon = baru
            m.save(update_fields=["ikon"])


class Migration(migrations.Migration):
    dependencies = [("menu", "0002_gambar_menu_dan_info")]
    operations = [migrations.RunPython(ubah_ikon, migrations.RunPython.noop)]
