from django.db import models

class Dokumen(models.Model):
    nama = models.CharField(max_length=255)
    # file akan disimpan di sub-folder 'dokumen/' di dalam folder media
    file = models.FileField(upload_to='dokumen/') 
    tanggal_unggah = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama
    
class Pengguna(models.Model):
    email = models.EmailField()
    password = models.CharField(max_length=100)
    address_1 = models.TextField()
    address_2 = models.TextField(null=True, blank=True)
    city = models.CharField(max_length=20)
    state = models.TextField()
    zip_code = models.CharField(max_length=7)
    tanggal_join = models.DateField(auto_now=True)

    def __str__(self):
        return f'{self.email}'

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(null=True, blank=True)
    date_of_death = models.DateField('Died', null=True, blank=True)

    def __str__(self):
        return '%s, %s' % (self.last_name, self.first_name)

class Content(models.Model):
    # Relasi ke model Pengguna
    author = models.ForeignKey(Pengguna, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    summary = models.TextField()

    def __str__(self):
        return self.title