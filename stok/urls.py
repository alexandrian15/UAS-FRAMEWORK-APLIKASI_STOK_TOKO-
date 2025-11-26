from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import index, login_view, ProdukViewSet, KategoriViewSet

router = DefaultRouter()
router.register("produk", ProdukViewSet)
router.register("kategori", KategoriViewSet)

urlpatterns = [
    path("", index),
    path("api/login/", login_view, name="login"),
    path("api/", include(router.urls)),
]