
from django.db import models, transaction
from django.core.exceptions import ValidationError
from django.utils import timezone


# Armazena os dados dos livros da biblioteca
class Livro(models.Model):
    nome_livro = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    categoria = models.CharField(max_length=100)
    quantidade_total = models.PositiveIntegerField()
    quantidade_disponivel = models.PositiveIntegerField()

    # Verifica se a quantidade disponível não ultrapassa o total
    def clean(self):
        super().clean()

        if self.quantidade_disponivel > self.quantidade_total:
            raise ValidationError({
                'quantidade_disponivel': 'A quantidade disponível não pode ser maior que a quantidade total.'
            })

    def __str__(self):
        return self.nome_livro


# Armazena os dados dos clientes da biblioteca
class Cliente(models.Model):
    nome = models.CharField(max_length=150)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nome


# Armazena os dados dos empréstimos realizados
class Emprestimo(models.Model):

    # Cliente que realizou o empréstimo
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)

    # Livro que foi emprestado
    livro = models.ForeignKey(Livro, on_delete=models.PROTECT)

    # Data em que o empréstimo foi realizado
    data_emprestimo = models.DateField(auto_now_add=True)

    # Data prevista para a devolução
    data_prevista = models.DateField()

    # Data em que o livro foi devolvido
    data_devolucao = models.DateField(
        'Data de devolução',
        null=True,
        blank=True
    )

    # Situação atual do empréstimo
    situacao = models.CharField(
        'Situação',
        max_length=20,
        choices=[
            ('Emprestado', 'Emprestado'),
            ('Devolvido', 'Devolvido'),
        ],
        default='Emprestado'
    )

    # Retorna o nome do livro e do cliente no painel
    def __str__(self):
        return f'{self.livro} - {self.cliente}'

    # Realiza as validações do empréstimo
    def clean(self):
        super().clean()

        # Define a data do empréstimo para realizar as comparações
        data_base = self.data_emprestimo or timezone.localdate()

        # Verifica se a data prevista é anterior ao empréstimo
        if self.data_prevista and self.data_prevista < data_base:
            raise ValidationError({
                'data_prevista': 'A data prevista não pode ser anterior à data do empréstimo.'
            })

        # Verifica se a data de devolução é anterior ao empréstimo
        if self.data_devolucao and self.data_devolucao < data_base:
            raise ValidationError({
                'data_devolucao': 'A data de devolução não pode ser anterior à data do empréstimo.'
            })

        # Verifica se existe exemplar disponível para o empréstimo
        if self.situacao == 'Emprestado' and self.livro_id:

            livro = Livro.objects.get(pk=self.livro_id)

            # Verifica se este empréstimo já estava ativo com o mesmo livro
            if self.pk:
                emprestimo_anterior = Emprestimo.objects.filter(
                    pk=self.pk
                ).first()

                if emprestimo_anterior:
                    if (
                        emprestimo_anterior.situacao == 'Emprestado'
                        and emprestimo_anterior.livro_id == self.livro_id
                    ):
                        return

            if livro.quantidade_disponivel < 1:
                raise ValidationError({
                    'livro': 'Não há exemplares disponíveis deste livro.'
                })

    # Salva o empréstimo e atualiza a quantidade disponível do livro
    def save(self, *args, **kwargs):

        with transaction.atomic():

            # Verifica se o empréstimo já existe
            emprestimo_anterior = None

            if self.pk:
                emprestimo_anterior = Emprestimo.objects.filter(
                    pk=self.pk
                ).first()

            # Verifica se o empréstimo anterior estava ativo
            estava_emprestado = (
                emprestimo_anterior is not None
                and emprestimo_anterior.situacao == 'Emprestado'
            )

            # Verifica se o empréstimo atual está ativo
            vai_emprestar = self.situacao == 'Emprestado'

            # Verifica se precisamos retirar um exemplar do estoque
            precisa_retirar = (
                vai_emprestar
                and (
                    not estava_emprestado
                    or emprestimo_anterior.livro_id != self.livro_id
                )
            )

            # Busca o livro que será emprestado
            livro_novo = Livro.objects.select_for_update().get(
                pk=self.livro_id
            )

            # Retira um exemplar quando necessário
            if precisa_retirar:

                if livro_novo.quantidade_disponivel < 1:
                    raise ValidationError(
                        'Não há exemplares disponíveis deste livro.'
                    )

                livro_novo.quantidade_disponivel -= 1
                livro_novo.save(update_fields=['quantidade_disponivel'])

            # Devolve o exemplar ao estoque quando necessário
            if estava_emprestado and (
                not vai_emprestar
                or emprestimo_anterior.livro_id != self.livro_id
            ):

                livro_anterior = Livro.objects.select_for_update().get(
                    pk=emprestimo_anterior.livro_id
                )

                livro_anterior.quantidade_disponivel += 1
                livro_anterior.save(update_fields=['quantidade_disponivel'])

            # Salva os dados do empréstimo
            super().save(*args, **kwargs)
