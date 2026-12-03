from django import forms
from .models import Livro, Cliente, Emprestimo


# Formulário de cadastro de livros
class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = [
            'nome_livro',
            'autor',
            'categoria',
            'quantidade_total',
            'quantidade_disponivel'
        ]


# Formulário de cadastr clientes
class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = [
            'nome',
            'cpf',
            'telefone',
            'email'
        ]


# Formulário de cadastro de empréstimos
class EmprestimoForm(forms.ModelForm):
    class Meta:
        model = Emprestimo
        fields = [
            'cliente',
            'livro',
            'data_prevista'
        ]
        