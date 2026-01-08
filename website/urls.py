from django.urls import path
from .views import home, about, login_mahasiswa, logout_mahasiswa, berita

urlpatterns = [
    path('', home, name='home'),              
    path('login/', login_mahasiswa, name='login'),
    path('logout/', logout_mahasiswa, name='logout'),
    path('about/', about, name='about'),
    path('berita/', berita, name='berita'),
]

