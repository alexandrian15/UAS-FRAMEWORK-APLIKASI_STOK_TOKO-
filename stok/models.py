from django.db import models
from django.contrib.auth.models import User

class Kategori(models.Model):
    """Model untuk kategori produk"""
    nama = models.CharField(max_length=100, verbose_name="Nama Kategori")
    deskripsi = models.TextField(blank=True, verbose_name="Deskripsi")
    dibuat_pada = models.DateTimeField(auto_now_add=True)
    diupdate_pada = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Kategori"
        verbose_name_plural = "Kategori"
        ordering = ['nama']
    
    def __str__(self):
        return self.nama


class Produk(models.Model):
    """Model untuk produk"""
    kode_produk = models.CharField(max_length=50, unique=True, verbose_name="Kode Produk")
    nama = models.CharField(max_length=200, verbose_name="Nama Produk")
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE, related_name='produk')
    harga_beli = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="Harga Beli")
    harga_jual = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="Harga Jual")
    stok = models.IntegerField(default=0, verbose_name="Stok")
    stok_minimum = models.IntegerField(default=10, verbose_name="Stok Minimum")
    satuan = models.CharField(max_length=50, verbose_name="Satuan", help_text="Contoh: Pcs, Kg, Box")
    deskripsi = models.TextField(blank=True, verbose_name="Deskripsi")
    gambar = models.ImageField(upload_to='produk/', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name="Aktif")
    tanggal_ditambahkan = models.DateTimeField(auto_now_add=True)
    tanggal_diupdate = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Produk"
        verbose_name_plural = "Produk"
        ordering = ['-tanggal_ditambahkan']
    
    def __str__(self):
        return f"{self.kode_produk} - {self.nama}"
    
    @property
    def margin(self):
        """Hitung margin keuntungan"""
        return self.harga_jual - self.harga_beli
    
    @property
    def margin_persen(self):
        """Hitung margin dalam persen"""
        if self.harga_beli > 0:
            return (self.margin / self.harga_beli) * 100
        return 0
    
    @property
    def is_stok_rendah(self):
        """Cek apakah stok rendah"""
        return self.stok <= self.stok_minimum


class RiwayatStok(models.Model):
    """Model untuk riwayat perubahan stok"""
    JENIS_TRANSAKSI = [
        ('masuk', 'Stok Masuk'),
        ('keluar', 'Stok Keluar'),
        ('adjustment', 'Penyesuaian'),
    ]
    
    produk = models.ForeignKey(Produk, on_delete=models.CASCADE, related_name='riwayat_stok')
    jenis = models.CharField(max_length=20, choices=JENIS_TRANSAKSI, verbose_name="Jenis Transaksi")
    jumlah = models.IntegerField(verbose_name="Jumlah")
    stok_sebelum = models.IntegerField(verbose_name="Stok Sebelum")
    stok_sesudah = models.IntegerField(verbose_name="Stok Sesudah")
    keterangan = models.TextField(blank=True, verbose_name="Keterangan")
    referensi = models.CharField(max_length=100, blank=True, verbose_name="No. Referensi")
    tanggal = models.DateTimeField(auto_now_add=True, verbose_name="Tanggal")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="User")
    
    class Meta:
        verbose_name = "Riwayat Stok"
        verbose_name_plural = "Riwayat Stok"
        ordering = ['-tanggal']
    
    def __str__(self):
        return f"{self.produk.nama} - {self.get_jenis_display()} - {self.jumlah}"


class Supplier(models.Model):
    """Model untuk supplier"""
    kode = models.CharField(max_length=50, unique=True, verbose_name="Kode Supplier")
    nama = models.CharField(max_length=200, verbose_name="Nama Supplier")
    alamat = models.TextField(verbose_name="Alamat")
    telepon = models.CharField(max_length=20, verbose_name="Telepon")
    email = models.EmailField(blank=True, verbose_name="Email")
    kontak_person = models.CharField(max_length=100, blank=True, verbose_name="Kontak Person")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")
    dibuat_pada = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Supplier"
        verbose_name_plural = "Supplier"
        ordering = ['nama']
    
    def __str__(self):
        return self.nama