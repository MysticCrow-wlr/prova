from django.db import models
from django.contrib.auth.models import User

class Fabricante(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome

class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    
    class Meta:
        verbose_name_plural = "Categorias"

    def __str__(self):
        return self.nome

class Produto(models.Model):
    # Informações que o produto prescisa ter para cadastrar o produto
    codigo = models.CharField(max_length=100, unique=True, help_text="SKU ou Código de Barras")
    modelo = models.CharField(max_length=200, help_text="Ex: iPhone 15 Pro, Galaxy S24, Notebook Dell G15")
    fabricante = models.ForeignKey(Fabricante, on_delete=models.PROTECT)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT)
    preco = models.DecimalField(max_digits=10, decimal_places=2)

    # especificações, para colocar as informações do produto. Obrigatorios ter : Armazenamento, cor ,etc
    especificacoes = models.TextField(
        blank=True, 
        null=True,
        help_text="Descrição livre ou notas sobre o produto." # Novo texto de ajuda
    )

    # Controle de estoque
    estoque_atual = models.PositiveIntegerField(default=0)
    
    # Se o produto estiver abaixo do limite definido no estoque, vai mostrar um aviso
    estoque_minimo = models.PositiveIntegerField(
        default=5, 
        help_text="Alertar quando o estoque chegar neste nível"
    )

    # --- Outros ---
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.fabricante.nome} {self.modelo} ({self.estoque_atual} em estoque)"

    #  verificar o status do estoque
    @property
    def em_estoque_baixo(self):
        return self.estoque_atual <= self.estoque_minimo