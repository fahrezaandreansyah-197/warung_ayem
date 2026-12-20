from .models import InfoWarung


def info_warung(request):
    info = InfoWarung.ambil()
    return {
        "info": info,
        "wa_umum": info.wa_url(f"Halo {info.nama_pendek}, saya ingin bertanya."),
    }
