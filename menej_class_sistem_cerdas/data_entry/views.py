from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .forms import PenggunaForm, AddressForm, ContentForm # Pastikan AddressForm di-import
from .models import Pengguna
from .forms import ContentForm
from django.shortcuts import render
from .forms import SearchPenggunaByStateForm  # Pastikan nama form sesuai dengan di forms.py
from .models import Pengguna

from django.shortcuts import render, redirect
from .forms import DokumenForm

def unggah_dokumen(request):
    if request.method == 'POST':
        form = DokumenForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # TAMBAHKAN 'data_entry:' di depan 'unggah_dokumen'
            return redirect('data_entry:unggah_dokumen') 
    else:
        form = DokumenForm()
    return render(request, 'data_entry/unggah_dokumen.html', {'form': form})

def search_pengguna_by_state(request):
    # Inisialisasi variabel awal agar tidak error saat pertama kali load (GET)
    pesan = None
    tampil = None
    listpengguna = None
    status = None
    
    if request.method == 'POST':
        # Mengisi form dengan data yang dikirim user melalui POST
        form = SearchPenggunaByStateForm(request.POST)
        
        if form.is_valid():
            # Mengambil nilai state yang dipilih user dari form
            state = form.cleaned_data['state']
            
            # Melakukan filter ke database berdasarkan kriteria state
            listpengguna = Pengguna.objects.filter(state=state)
            
            # Cek apakah hasil pencarian kosong
            if not listpengguna.exists():
                pesan = "Data Pengguna tidak ditemukan"
                status = True
            else:
                tampil = True
    else:
        # Jika akses pertama kali (GET), tampilkan form kosong
        form = SearchPenggunaByStateForm()

    # Memasukkan semua variabel ke dalam dictionary context untuk dikirim ke template
    context = {
        'form': form,
        'tampil': tampil,
        'pesan': pesan,
        'status': status,
        'list_pengguna': listpengguna,
    }
    
    # Render ke file HTML tujuan
    return render(request, 'data_entry/list_pengguna.html', context)
# --- 1. Fungsi untuk Halaman Utama Data Entry (Latihan Awal menggunakan AddressForm) ---
def set_data_entry(request):
    form = AddressForm() # Menggunakan form dari class AddressForm di forms.py
    context = {'form': form}
    return render(request, 'data_entry/input_data_1.html', context)

# --- 2. Fungsi Utama Bagian E (Simpan ke Database & Tampil Tabel) ---
def set_pengguna(request):
    list_pengguna = Pengguna.objects.all().order_by('-id')
    form = PenggunaForm()
    if request.method == "POST":
        form = PenggunaForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            request.session['email'] = email
            request.session.modified = True
            form.save()
            form.save()
            list_pengguna = Pengguna.objects.all().order_by('-id')
            form = PenggunaForm()
            
    context = {
        'form': form,
        'list_pengguna': list_pengguna,
    }
    return render(request, 'data_entry/input_data_1.html', context)

# --- 3. Fungsi untuk Melihat Detail Pengguna ---
def view_pengguna(request, id):
    pengguna = get_object_or_404(Pengguna, pk=id)
    return render(request, 'data_entry/pengguna_detail.html', {'user_id': pengguna.id})

# --- 4. Fungsi API JSON (Dipakai AJAX di halaman detail) ---
def get_pengguna_detail_api(request, user_id):
    try:
        pengguna = Pengguna.objects.get(pk=user_id)
        data = {
            'email': pengguna.email,
            'address_1': pengguna.address_1,
            'address_2': pengguna.address_2,
            'city': pengguna.city,
            'state': pengguna.state,
            'zip_code': pengguna.zip_code,
            'tanggal_join': pengguna.tanggal_join.strftime('%d %B %Y'),
        }
        return JsonResponse(data)
    except Pengguna.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)

# --- 5. Fungsi untuk Menampilkan dan Menyimpan Konten (Relasi Parent-Child) ---
def set_content(request):
    # 1. Ambil email dari session [cite: 197]
    email_session = request.session.get('email', None)
    initial_data = {}
    pengguna_aktif = None

    if email_session:
        try:
            # 2. Cari objek pengguna berdasarkan email session [cite: 197]
            pengguna_aktif = Pengguna.objects.get(email=email_session)
            # 3. Masukkan ke initial data agar Author otomatis terisi [cite: 197]
            initial_data = {'author': pengguna_aktif}
        except Pengguna.DoesNotExist:
            pass

    if request.method == 'POST':
        form = ContentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('data_entry:set_content')
    else:
        # Form dibuat dengan data awal dari session [cite: 197]
        form = ContentForm(initial=initial_data)

    context = {
        'form': form,
        'email_p': email_session, # Untuk menampilkan teks "Email: ..." di atas form
        'pengguna': pengguna_aktif,
    }
    return render(request, 'data_entry/create_content.html', context)