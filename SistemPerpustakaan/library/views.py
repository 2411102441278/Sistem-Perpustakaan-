from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth.decorators import login_required

from .models import (
    Buku,
    Anggota,
    Peminjaman,
    Pengembalian
)

from .forms import (
    BukuForm,
    AnggotaForm,
    PeminjamanForm,
    PengembalianForm
)


@login_required
def dashboard(request):

    total_buku = Buku.objects.count()

    total_anggota = Anggota.objects.count()

    total_peminjaman = Peminjaman.objects.count()

    total_pengembalian = Pengembalian.objects.count()

    total_denda = 0

    for item in Pengembalian.objects.all():
        total_denda += item.total_denda

    context = {

        'total_buku': total_buku,

        'total_anggota': total_anggota,

        'total_peminjaman': total_peminjaman,

        'total_pengembalian': total_pengembalian,

        'total_denda': total_denda
    }

    return render(
        request,
        'dashboard.html',
        context
    )


# ======================
# BUKU
# ======================

@login_required
def buku_list(request):

    keyword = request.GET.get(
        'q'
    )

    data = Buku.objects.all()

    if keyword:

        data = data.filter(
            judul__icontains=keyword
        )

    return render(
        request,
        'buku/list.html',
        {
            'data': data
        }
    )


@login_required
def buku_create(request):

    form = BukuForm(
        request.POST or None,
        request.FILES or None
    )

    if form.is_valid():

        form.save()

        return redirect('buku_list')

    return render(
        request,
        'buku/form.html',
        {
            'form': form
        }
    )


@login_required
def buku_update(request, pk):

    buku = get_object_or_404(
        Buku,
        pk=pk
    )

    form = BukuForm(
        request.POST or None,
        request.FILES or None,
        instance=buku
    )

    if form.is_valid():

        form.save()

        return redirect('buku_list')

    return render(
        request,
        'buku/form.html',
        {
            'form': form
        }
    )


@login_required
def buku_delete(request, pk):

    buku = get_object_or_404(
        Buku,
        pk=pk
    )

    if request.method == 'POST':

        buku.delete()

        return redirect(
            'buku_list'
        )

    return render(
        request,
        'buku/delete.html',
        {
            'buku': buku
        }
    )


# ======================
# ANGGOTA
# ======================

@login_required
def anggota_list(request):

    keyword = request.GET.get(
        'q'
    )

    data = Anggota.objects.all()

    if keyword:

        data = data.filter(
            nama__icontains=keyword
        )

    return render(
        request,
        'anggota/list.html',
        {
            'data': data
        }
    )


@login_required
def anggota_create(request):

    form = AnggotaForm(
        request.POST or None
    )

    if form.is_valid():

        form.save()

        return redirect(
            'anggota_list'
        )

    return render(
        request,
        'anggota/form.html',
        {
            'form': form
        }
    )


@login_required
def anggota_update(request, pk):

    anggota = get_object_or_404(
        Anggota,
        pk=pk
    )

    form = AnggotaForm(
        request.POST or None,
        instance=anggota
    )

    if form.is_valid():

        form.save()

        return redirect(
            'anggota_list'
        )

    return render(
        request,
        'anggota/form.html',
        {
            'form': form
        }
    )


@login_required
def anggota_delete(request, pk):

    anggota = get_object_or_404(
        Anggota,
        pk=pk
    )

    if request.method == 'POST':

        anggota.delete()

        return redirect(
            'anggota_list'
        )

    return render(
        request,
        'anggota/delete.html',
        {
            'anggota': anggota
        }
    )


# ======================
# PEMINJAMAN
# ======================

@login_required
def peminjaman_list(request):

    data = Peminjaman.objects.all()

    return render(
        request,
        'peminjaman/list.html',
        {
            'data': data
        }
    )


@login_required
def peminjaman_create(request):

    if request.method == 'POST':

        form = PeminjamanForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect(
                'peminjaman_list'
            )

    else:

        form = PeminjamanForm()

    return render(
        request,
        'peminjaman/form.html',
        {
            'form': form
        }
    )


@login_required
def peminjaman_update(request, pk):

    pinjam = get_object_or_404(
        Peminjaman,
        pk=pk
    )

    form = PeminjamanForm(
        request.POST or None,
        instance=pinjam
    )

    if form.is_valid():

        form.save()

        return redirect(
            'peminjaman_list'
        )

    return render(
        request,
        'peminjaman/form.html',
        {
            'form': form
        }
    )


@login_required
def peminjaman_delete(request, pk):

    pinjam = get_object_or_404(
        Peminjaman,
        pk=pk
    )

    if request.method == 'POST':

        pinjam.delete()

        return redirect(
            'peminjaman_list'
        )

    return render(
        request,
        'peminjaman/delete.html',
        {
            'pinjam': pinjam
        }
    )


# ======================
# PENGEMBALIAN
# ======================

@login_required
def pengembalian_list(request):

    data = Pengembalian.objects.all()

    return render(
        request,
        'pengembalian/list.html',
        {
            'data': data
        }
    )


@login_required
def pengembalian_create(request):

    from datetime import date


@login_required
def pengembalian_create(request):

    form = PengembalianForm(
        request.POST or None
    )

    if form.is_valid():

        pengembalian = form.save(
            commit=False
        )

        pinjam = pengembalian.peminjaman

        terlambat = (
            pengembalian.tanggal_dikembalikan -
            pinjam.tanggal_kembali
        ).days

        if terlambat > 0:

            pengembalian.total_denda = (
                terlambat * 1000
            )

        pinjam.status = 'Dikembalikan'

        pinjam.save()

        buku = pinjam.buku

        buku.stok += 1

        buku.save()

        pengembalian.save()

        return redirect(
            'pengembalian_list'
        )

    return render(
        request,
        'pengembalian/form.html',
        {
            'form': form
        }
    )


@login_required
def pengembalian_delete(request, pk):

    data = get_object_or_404(
        Pengembalian,
        pk=pk
    )

    if request.method == 'POST':

        data.delete()

        return redirect(
            'pengembalian_list'
        )

    return render(
        request,
        'pengembalian/delete.html',
        {
            'data': data
        }
    )