from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from django.contrib.auth import authenticate
from django.db.models import Sum
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from .models import Kategori, Produk
from .serializers import KategoriSerializer, ProdukListSerializer, ProdukDetailSerializer

# ========== FRONTEND PAGE ==========
def index(request):
    return render(request, "index.html", {"year": 2024})


# ========== LOGIN/LOGOUT ==========
@csrf_exempt
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    if user:
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token': token.key, 'username': user.username})
    return Response({'error': 'Username atau password salah'}, status=status.HTTP_401_UNAUTHORIZED)


# ========== KATEGORI ==========
class KategoriViewSet(viewsets.ModelViewSet):
    queryset = Kategori.objects.all().order_by('id')
    serializer_class = KategoriSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        # butuh login untuk create/update/delete
        return [IsAuthenticated()]


# ========== PRODUK ==========
class ProdukViewSet(viewsets.ModelViewSet):
    queryset = Produk.objects.all().order_by('id')

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]

    def get_serializer_class(self):
        if self.action == 'list':
            return ProdukListSerializer
        return ProdukDetailSerializer

    def get_queryset(self):
        return Produk.objects.all().order_by('id')

    