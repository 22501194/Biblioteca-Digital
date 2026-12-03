from django.contrib import admin
from .models import Livro, Cliente, Emprestimo


# Personaliza a exibição dos livros
@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = (
        'nome_livro',
        'autor',
        'categoria',
        'quantidade_total',
        'quantidade_disponivel'
    )


# Personaliza a exibição dos clientes
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = (
        'nome',
        'cpf',
        'telefone',
        'email'
    )


# Personaliza a exibição dos empréstimos
@admin.register(Emprestimo)
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = (
        'cliente',
        'livro',
        'data_emprestimo',
        'data_prevista',
        'data_devolucao',
        'situacao'
    )