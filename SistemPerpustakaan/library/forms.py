from django import forms

from .models import (
    Buku,
    Anggota,
    Peminjaman,
    Pengembalian
)


class BukuForm(forms.ModelForm):

    class Meta:
        model = Buku

        fields = [
            'judul',
            'penulis',
            'penerbit',
            'tahun',
            'stok',
            'cover'
        ]

        widgets = {

            'judul': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'penulis': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'penerbit': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'tahun': forms.NumberInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'stok': forms.NumberInput(
                attrs={
                    'class': 'form-control'
                }
            ),
        }


class AnggotaForm(forms.ModelForm):

    class Meta:
        model = Anggota

        fields = '__all__'

        widgets = {

            'nama': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'alamat': forms.Textarea(
                attrs={
                    'class': 'form-control'
                }
            ),

            'telepon': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control'
                }
            ),
        }


class PeminjamanForm(forms.ModelForm):

    class Meta:
        model = Peminjaman

        fields = '__all__'

        widgets = {

            'anggota': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'buku': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'tanggal_pinjam': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

            'tanggal_kembali': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

            'status': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'denda': forms.NumberInput(
                attrs={
                    'class': 'form-control'
                }
            )
        }


class PengembalianForm(forms.ModelForm):

    class Meta:
        model = Pengembalian

        fields = '__all__'

        widgets = {

            'peminjaman': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'tanggal_dikembalikan': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

            'total_denda': forms.NumberInput(
                attrs={
                    'class': 'form-control'
                }
            )
        }