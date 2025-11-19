from rest_framework import viewsets
from .models import Produto, Fabricante, Categoria
from .serializers import ProdutoSerializer, FabricanteSerializer, CategoriaSerializer

class ProdutoViewSet(viewsets.ModelViewSet):

    queryset = Produto.objects.all().order_by('modelo')
    serializer_class = ProdutoSerializer

class FabricanteViewSet(viewsets.ModelViewSet):

    queryset = Fabricante.objects.all()
    serializer_class = FabricanteSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
  
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer