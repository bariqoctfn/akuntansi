from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Berita, Statistik

def home(request):
    statistik = Statistik.objects.first()
    return render(request, 'website/index.html', {
        'statistik': statistik
    })

def about(request):
    return render(request, 'website/about.html')

def berita(request):
    daftar_berita = Berita.objects.order_by('-tanggal')
    return render(request, 'website/berita.html', {
        'berita': daftar_berita
    })

def login_mahasiswa(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')   # 👈 KEMBALI KE WEBSITE PUBLIK
        else:
            return render(request, 'website/login.html', {
                'error': 'Username atau password salah'
            })

    return render(request, 'website/login.html')



@login_required
def dashboard_mahasiswa(request):
    if request.user.is_staff:
        return redirect('home')

    return render(request, 'website/dashboard.html')


def logout_mahasiswa(request):
    logout(request)
    return redirect('home')

