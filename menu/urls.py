from django.urls import path

from . import views

urlpatterns = [
    path("", views.beranda, name="beranda"),
    path("menu/", views.daftar_menu, name="menu"),
    path("tentang/", views.tentang, name="tentang"),
    path("lokasi/", views.lokasi, name="lokasi"),
]
