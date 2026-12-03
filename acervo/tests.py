from django.test import TestCase

from .models import Livro, Cliente, Emprestimo
from datetime import date, timedelta


class LivroModelTest(TestCase):

    def setUp(self):
        self.livro = Livro.objects.create(
            nome_livro='Livro de Teste',
            autor='Autor Teste',
            categoria='Literatura',
            quantidade_total=5,
            quantidade_disponivel=5
        )

    def test_livro_cadastrado(self):
        self.assertEqual(self.livro.nome_livro, 'Livro de Teste')

    def test_nome_livro(self):
        self.assertEqual(str(self.livro), 'Livro de Teste')


class EmprestimoModelTest(TestCase):

    def setUp(self):
        self.livro = Livro.objects.create(
            nome_livro='Dom Casmurro',
            autor='Machado de Assis',
            categoria='Romance',
            quantidade_total=5,
            quantidade_disponivel=5
        )

        self.cliente = Cliente.objects.create(
            nome='Cliente Teste',
            cpf='12345678900',
            telefone='61999999999',
            email='cliente@teste.com'
        )

    def test_emprestimo_reduz_estoque(self):
        Emprestimo.objects.create(
            cliente=self.cliente,
            livro=self.livro,
            data_prevista=date.today() + timedelta(days=7)
        )

        self.livro.refresh_from_db()

        self.assertEqual(self.livro.quantidade_disponivel, 4)

    def test_devolucao_restabelece_estoque(self):
        emprestimo = Emprestimo.objects.create(
            cliente=self.cliente,
            livro=self.livro,
            data_prevista=date.today() + timedelta(days=7)
        )

        emprestimo.situacao = 'Devolvido'
        emprestimo.data_devolucao = date.today()
        emprestimo.save()

        self.livro.refresh_from_db()

        self.assertEqual(self.livro.quantidade_disponivel, 5)

    


        