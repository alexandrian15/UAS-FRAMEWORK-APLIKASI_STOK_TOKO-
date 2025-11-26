from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Kategori, Produk, RiwayatStok, Supplier


class UserSerializer(serializers.ModelSerializer):
    """Serializer untuk User"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class KategoriSerializer(serializers.ModelSerializer):
    """Serializer untuk Kategori"""
    jumlah_produk = serializers.SerializerMethodField()
    
    class Meta:
        model = Kategori
        fields = ['id', 'nama', 'deskripsi', 'jumlah_produk', 'dibuat_pada', 'diupdate_pada']
        read_only_fields = ['dibuat_pada', 'diupdate_pada']
    
    def get_jumlah_produk(self, obj):
        return obj.produk.count()


class ProdukListSerializer(serializers.ModelSerializer):
    """Serializer untuk list produk (ringkas)"""
    kategori_nama = serializers.CharField(source='kategori.nama', read_only=True)
    margin = serializers.DecimalField(max_digits=15, decimal_places=2, read_only=True)
    is_stok_rendah = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Produk
        fields = [
            'id', 'kode_produk', 'nama', 'kategori', 'kategori_nama',
            'harga_beli', 'harga_jual', 'margin', 'stok', 'stok_minimum',
            'satuan', 'is_stok_rendah', 'is_active'
        ]


class ProdukDetailSerializer(serializers.ModelSerializer):
    """Serializer untuk detail produk (lengkap)"""
    kategori_nama = serializers.CharField(source='kategori.nama', read_only=True)
    margin = serializers.DecimalField(max_digits=15, decimal_places=2, read_only=True)
    margin_persen = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    is_stok_rendah = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Produk
        fields = '__all__'
        read_only_fields = ['tanggal_ditambahkan', 'tanggal_diupdate']


class RiwayatStokSerializer(serializers.ModelSerializer):
    """Serializer untuk Riwayat Stok"""
    produk_nama = serializers.CharField(source='produk.nama', read_only=True)
    produk_kode = serializers.CharField(source='produk.kode_produk', read_only=True)
    user_username = serializers.CharField(source='user.username', read_only=True)
    jenis_display = serializers.CharField(source='get_jenis_display', read_only=True)
    
    class Meta:
        model = RiwayatStok
        fields = [
            'id', 'produk', 'produk_nama', 'produk_kode', 
            'jenis', 'jenis_display', 'jumlah',
            'stok_sebelum', 'stok_sesudah', 'keterangan',
            'referensi', 'tanggal', 'user', 'user_username'
        ]
        read_only_fields = ['tanggal', 'stok_sebelum', 'stok_sesudah', 'user']


class SupplierSerializer(serializers.ModelSerializer):
    """Serializer untuk Supplier"""
    class Meta:
        model = Supplier
        fields = '__all__'
        read_only_fields = ['dibuat_pada']


class UpdateStokSerializer(serializers.Serializer):
    """Serializer untuk update stok"""
    jenis = serializers.ChoiceField(choices=['masuk', 'keluar', 'adjustment'])
    jumlah = serializers.IntegerField(min_value=1)
    keterangan = serializers.CharField(required=False, allow_blank=True)
    referensi = serializers.CharField(required=False, allow_blank=True)