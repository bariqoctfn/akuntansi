from django.db import models
from django.contrib.auth.models import User

class Dosen(models.Model):
    nidn = models.CharField(max_length=20, unique=True)
    nama = models.CharField(max_length=100)
    email = models.EmailField()
    bidang_keahlian = models.CharField(max_length=100)

    def __str__(self):
        return self.nama


class Mahasiswa(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nim = models.CharField(max_length=15, unique=True)
    nama = models.CharField(max_length=100)
    angkatan = models.IntegerField()
    dosen_wali = models.ForeignKey(
        Dosen,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.nama
    
class Berita(models.Model):
    judul = models.CharField(max_length=200)
    isi = models.TextField()
    gambar = models.ImageField(upload_to='berita/', blank=True, null=True)
    tanggal = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.judul

class Statistik(models.Model):
    dosen_tetap = models.PositiveIntegerField(default=0)
    pengajar_doktor = models.PositiveIntegerField(default=0)
    mahasiswa_aktif = models.PositiveIntegerField(default=0)

    def __str__(self):
        return "Statistik Program Studi"

