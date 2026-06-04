from .models import Pengguna
from .models import Content
from .models import Dokumen
from django import forms # 

STATES = ( # 
    ('', 'Choose...'),
    ('DKI', 'Daerah Khusu Ibu Kota'),
    ('DIV', 'Daerah istimewa Yogyakarta'),
    ('JABAR', 'Jawa Barat'),
)

class DokumenForm(forms.ModelForm):
    class Meta:
        model = Dokumen
        fields = ['nama', 'file']

class SearchPenggunaByStateForm(forms.Form):
    state = forms.ChoiceField(choices=STATES)

class AddressForm(forms.Form): # 
    email = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Email'}))
    password = forms.CharField(widget=forms.PasswordInput())
    address_1 = forms.CharField(
        label='Address',
        widget=forms.TextInput(attrs={'placeholder': '1234 Main St'})
    )
    address_2 = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Apartment, studio, or floor'})
    )
    city = forms.CharField()
    state = forms.ChoiceField(choices=STATES)
    zip_code = forms.CharField(label='Zip')
    check_me_out = forms.BooleanField(required=False)

class PenggunaForm(forms.ModelForm):
    # Kita tambahkan state ChoiceField manual agar muncul dropdown
    state = forms.ChoiceField(choices=STATES)

    class Meta:
        model = Pengguna
        # Kita masukkan semua field kecuali tanggal_join karena otomatis
        exclude = ['tanggal_join',]

class ContentForm(forms.ModelForm):
    class Meta:
        model = Content
        fields = ['title', 'author', 'summary']