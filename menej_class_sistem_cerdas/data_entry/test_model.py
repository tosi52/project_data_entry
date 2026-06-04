from django.test import TestCase
from data_entry.models import Pengguna

class PenggunaModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Membuat objek dummy satu kali untuk digunakan di semua metode test
        print('SetupTestData dijalankan')
        Pengguna.objects.create(
            email='aku@gmail.com', 
            password='pwdkurumit',
            address_1='kampus A Usakti, Grogol'
        )

    def test_email_label(self):
        print('test email label dijalankan')
        pengguna = Pengguna.objects.get(id=1)
        # Mengambil verbose_name (label) dari field email
        field_label = pengguna._meta.get_field('email').verbose_name
        self.assertEqual(field_label, 'email')

    def test_password_max_length(self):
        print('test_password_max_length dijalankan')
        pengguna = Pengguna.objects.get(id=1)
        # Mengecek apakah max_length sesuai dengan desain (100)
        max_length = pengguna._meta.get_field('password').max_length
        self.assertEqual(max_length, 100)

    def test_object_name_is_email(self):
        print('test_object_name_is_email dijalankan')
        pengguna = Pengguna.objects.get(id=1)
        # Mengecek apakah fungsi __str__ pada model mengembalikan email
        expected_object_name = f'{pengguna.email}'
        self.assertEqual(str(pengguna), expected_object_name)