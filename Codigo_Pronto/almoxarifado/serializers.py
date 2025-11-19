from rest_framework import serializers
from .models import Produto, Fabricante, Categoria

class FabricanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fabricante
        fields = '__all__'

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


class ProdutoSerializer(serializers.ModelSerializer):
    fabricante_nome = serializers.CharField(source='fabricante.nome', read_only=True)
    categoria_nome = serializers.CharField(source='categoria.nome', read_only=True)

    em_estoque_baixo = serializers.BooleanField(read_only=True)

class Meta:
        model = Produto
        fields = [
            'id', 'codigo', 'modelo', 
            'fabricante',  
            'categoria',   
            'preco', 'especificacoes', 'estoque_atual', 'estoque_minimo', 
            'criado_em', 'atualizado_em',
            
            'fabricante_nome', 'categoria_nome', 'em_estoque_baixo' 
        ]