from django.urls import path

from . import views

urlpatterns = [

    # Dashboard
    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    # Buku
    path(
        'buku/',
        views.buku_list,
        name='buku_list'
    ),

    path(
        'buku/tambah/',
        views.buku_create,
        name='buku_create'
    ),

    path(
        'buku/edit/<int:pk>/',
        views.buku_update,
        name='buku_update'
    ),

    path(
        'buku/hapus/<int:pk>/',
        views.buku_delete,
        name='buku_delete'
    ),

    # Anggota
    path(
        'anggota/',
        views.anggota_list,
        name='anggota_list'
    ),

    path(
        'anggota/tambah/',
        views.anggota_create,
        name='anggota_create'
    ),

    path(
        'anggota/edit/<int:pk>/',
        views.anggota_update,
        name='anggota_update'
    ),

    path(
        'anggota/hapus/<int:pk>/',
        views.anggota_delete,
        name='anggota_delete'
    ),

    # Peminjaman
    path(
        'peminjaman/',
        views.peminjaman_list,
        name='peminjaman_list'
    ),

    path(
        'peminjaman/tambah/',
        views.peminjaman_create,
        name='peminjaman_create'
    ),

    path(
        'peminjaman/edit/<int:pk>/',
        views.peminjaman_update,
        name='peminjaman_update'
    ),

    path(
        'peminjaman/hapus/<int:pk>/',
        views.peminjaman_delete,
        name='peminjaman_delete'
    ),

    # Pengembalian
    path(
        'pengembalian/',
        views.pengembalian_list,
        name='pengembalian_list'
    ),

    path(
        'pengembalian/tambah/',
        views.pengembalian_create,
        name='pengembalian_create'
    ),

    path(
        'pengembalian/hapus/<int:pk>/',
        views.pengembalian_delete,
        name='pengembalian_delete'
    ),
]