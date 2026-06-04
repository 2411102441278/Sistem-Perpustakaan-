from django.contrib import admin

from .models import (
    Buku,
    Anggota,
    Peminjaman,
    Pengembalian
)


@admin.register(Buku)
class BukuAdmin(admin.ModelAdmin):

    list_display = (
        'judul',
        'penulis',
        'penerbit',
        'tahun',
        'stok'
    )

    search_fields = (
        'judul',
        'penulis'
    )


@admin.register(Anggota)
class AnggotaAdmin(admin.ModelAdmin):

    list_display = (
        'nama',
        'telepon',
        'email'
    )

    search_fields = (
        'nama',
        'email'
    )


@admin.register(Peminjaman)
class PeminjamanAdmin(admin.ModelAdmin):

    list_display = (
        'anggota',
        'buku',
        'tanggal_pinjam',
        'tanggal_kembali',
        'status',
        'denda'
    )

    list_filter = (
        'status',
    )


@admin.register(Pengembalian)
class PengembalianAdmin(admin.ModelAdmin):

    list_display = (
        'peminjaman',
        'tanggal_dikembalikan',
        'total_denda'
    )