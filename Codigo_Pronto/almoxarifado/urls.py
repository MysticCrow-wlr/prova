from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProdutoViewSet, FabricanteViewSet, CategoriaViewSet

router = DefaultRouter()

router.register(r'produtos', ProdutoViewSet, basename='produto')
router.register(r'fabricantes', FabricanteViewSet, basename='fabricante')
router.register(r'categorias', CategoriaViewSet, basename='categoria')

urlpatterns = [
    path('', include(router.urls)),
]