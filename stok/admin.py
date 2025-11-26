from django.contrib import admin
from .models import Kategori, Produk, RiwayatStok, Supplier


@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ['id', 'nama', 'deskripsi', 'dibuat_pada']
    search_fields = ['nama', 'deskripsi']
    list_per_page = 20


@admin.register(Produk)
class ProdukAdmin(admin.ModelAdmin):
    list_display = [
        'kode_produk', 'nama', 'kategori', 'harga_beli', 
        'harga_jual', 'stok', 'satuan', 'is_active'
    ]
    list_filter = ['kategori', 'is_active', 'tanggal_ditambahkan']
    search_fields = ['kode_produk', 'nama', 'deskripsi']
    list_editable = ['is_active']
    list_per_page = 25
    readonly_fields = ['tanggal_ditambahkan', 'tanggal_diupdate']
    
    fieldsets = (
        ('Informasi Dasar', {
            'fields': ('kode_produk', 'nama', 'kategori', 'satuan', 'is_active')
        }),
        ('Harga & Stok', {
            'fields': ('harga_beli', 'harga_jual', 'stok', 'stok_minimum')
        }),
        ('Detail', {
            'fields': ('deskripsi', 'gambar')
        }),
        ('Timestamp', {
            'fields': ('tanggal_ditambahkan', 'tanggal_diupdate'),
            'classes': ('collapse',)
        }),
    )


@admin.register(RiwayatStok)
class RiwayatStokAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'tanggal', 'produk', 'jenis', 'jumlah', 
        'stok_sebelum', 'stok_sesudah', 'user'
    ]
    list_filter = ['jenis', 'tanggal']
    search_fields = ['produk__nama', 'produk__kode_produk', 'keterangan', 'referensi']
    readonly_fields = ['tanggal']
    list_per_page = 50
    date_hierarchy = 'tanggal'


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['kode', 'nama', 'telepon', 'email', 'is_active']
    search_fields = ['kode', 'nama', 'telepon', 'email']
    list_filter = ['is_active']
    list_editable = ['is_active']