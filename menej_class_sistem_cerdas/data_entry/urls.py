from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static

# Jangan lupa tambahkan app_name jika kamu menggunakan namespace di template
app_name = 'data_entry' 

urlpatterns = [
    path('data_entry/', views.set_data_entry, name='set_data_entry'),
    path('pengguna/', views.set_pengguna, name='set_pengguna'),
    # Ubah baris di bawah ini:
    path('pengguna/view/<int:id>/', views.view_pengguna, name='view_pengguna'), 
    path('api/pengguna/<int:user_id>/', views.get_pengguna_detail_api, name='get_pengguna_detail_api'),
    path('content/', views.set_content, name='set_content'),
    path('pengguna/listpenggunabystate', views.search_pengguna_by_state, name='search_pengguna_by_state'),
    path('upload/', views.unggah_dokumen, name='unggah_dokumen'),
]