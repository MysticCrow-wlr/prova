from django.contrib import admin
from .models import Produto, Fabricante, Categoria

@admin.register(Fabricante)
class FabricanteAdmin(admin.ModelAdmin):
    search_fields = ('nome',)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    search_fields = ('nome',)

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = (
        'modelo', 
        'fabricante', 
        'categoria', 
        'preco', 
        'estoque_atual', 
        'status_do_estoque'
    )

    list_filter = ('categoria', 'fabricante')

    search_fields = ('modelo', 'codigo', 'fabricante__nome')

    @admin.display(boolean=True, description='Estoque Baixo?')
    def status_do_estoque(self, obj):
        return obj.em_estoque_baixo