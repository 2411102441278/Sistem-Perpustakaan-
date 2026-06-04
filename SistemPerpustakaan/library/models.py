from django.db import models


class Buku(models.Model):

    judul = models.CharField(
        max_length=200
    )

    penulis = models.CharField(
        max_length=100
    )

    penerbit = models.CharField(
        max_length=100
    )

    tahun = models.IntegerField()

    stok = models.PositiveIntegerField()

    cover = models.ImageField(
        upload_to='cover/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.judul


class Anggota(models.Model):

    nama = models.CharField(
        max_length=100
    )

    alamat = models.TextField()

    telepon = models.CharField(
        max_length=20
    )

    email = models.EmailField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.nama


class Peminjaman(models.Model):

    STATUS = (
        ('Dipinjam', 'Dipinjam'),
        ('Dikembalikan', 'Dikembalikan')
    )

    anggota = models.ForeignKey(
        Anggota,
        on_delete=models.CASCADE
    )

    buku = models.ForeignKey(
        Buku,
        on_delete=models.CASCADE
    )

    tanggal_pinjam = models.DateField()

    tanggal_kembali = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='Dipinjam'
    )

    denda = models.IntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.anggota.nama} - {self.buku.judul}"


class Pengembalian(models.Model):

    peminjaman = models.OneToOneField(
        Peminjaman,
        on_delete=models.CASCADE
    )

    tanggal_dikembalikan = models.DateField()

    total_denda = models.IntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.peminjaman.buku.judul