from django.contrib import admin
from .models import Mahasiswa, Dosen, Berita, Statistik

@admin.register(Dosen)
class DosenAdmin(admin.ModelAdmin):
    list_display = ('nidn', 'nama', 'email', 'bidang_keahlian')
    search_fields = ('nama', 'nidn')


@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ('nim', 'nama', 'angkatan', 'dosen_wali')
    search_fields = ('nama', 'nim')
    list_filter = ('angkatan',)

@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display = ('judul', 'tanggal')
    search_fields = ('judul',)

@admin.register(Statistik)
class StatistikAdmin(admin.ModelAdmin):
    list_display = (
        'dosen_tetap',
        'pengajar_doktor',
        'mahasiswa_aktif',
    )
    