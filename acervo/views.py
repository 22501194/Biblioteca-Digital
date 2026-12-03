import requests

from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Sum
from django.utils import timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Livro, Cliente, Emprestimo
from .forms import LivroForm, ClienteForm, EmprestimoForm
from .serializers import LivroSerializer
from django.core.paginator import Paginator


# Exibe os livros cadastrados e permite pesquisar por título ou autor

def listar_livros(request):
    termo = request.GET.get('q', '')

    livros = Livro.objects.all().order_by('-id')

    # Filtra os livros de acordo com o que foi pesquisado
    if termo:
        livros = livros.filter(
            Q(nome_livro__icontains=termo) |
            Q(autor__icontains=termo)
        )

    paginator = Paginator(livros, 10)
    pagina = request.GET.get('page')
    livros = paginator.get_page(pagina)

    return render(
        request,
        'acervo/lista_livros.html',
        {'livros': livros, 'termo': termo}
    )



# Exibe e processa o formulário de cadastro de livros
def cadastrar_livro(request):

    if request.method == 'POST':
        formulario = LivroForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('listar_livros')

    else:
        formulario = LivroForm()

    return render(
        request,
        'acervo/cadastrar_livro.html',
        {'formulario': formulario}
    )

# Exibe todos os livros em uma tabela de gerenciamento, livros mais recentes no topo da listga


def gerenciar_livros(request):
    termo = request.GET.get('q', '')

    livros = Livro.objects.all().order_by('-id')

    if termo:
        livros = livros.filter(
            Q(nome_livro__icontains=termo) |
            Q(autor__icontains=termo) |
            Q(categoria__icontains=termo)
        )

    paginator = Paginator(livros, 10)
    pagina = request.GET.get('page')
    livros = paginator.get_page(pagina)

    return render(
        request,
        'acervo/gerenciar_livros.html',
        {'livros': livros, 'termo': termo}
    )



# Permite editar os dados de um livro cadastrado
def editar_livro(request, id):

    livro = Livro.objects.get(id=id)

    if request.method == 'POST':
        formulario = LivroForm(request.POST, instance=livro)

        if formulario.is_valid():
            formulario.save()
            return redirect('gerenciar_livros')

    else:
        formulario = LivroForm(instance=livro)

    return render(
        request,
        'acervo/editar_livro.html',
        {'formulario': formulario, 'livro': livro}
    )
# Permite excluir um livro do acervo
def excluir_livro(request, id):

    livro = Livro.objects.get(id=id)

    if request.method == 'POST':
        livro.delete()
        return redirect('gerenciar_livros')

    return render(
        request,
        'acervo/excluir_livro.html',
        {'livro': livro}
    )


# Exibe e processa o formulário de cadastro de clientes
def cadastrar_cliente(request):
    if request.method == 'POST':
        formulario = ClienteForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('listar_clientes')

    else:
        formulario = ClienteForm()

    return render(
        request,
        'acervo/cadastrar_cliente.html',
        {'formulario': formulario}
    )

# Exibe todos os clientes cadastrados
def listar_clientes(request):
    clientes = Cliente.objects.all()

    return render(
        request,
        'acervo/lista_clientes.html',
        {'clientes': clientes}
    )

# Exibe todos os clientes para gerenciamento
def gerenciar_clientes(request):
    clientes = Cliente.objects.all()

    return render(
        request,
        'acervo/gerenciar_clientes.html',
        {'clientes': clientes}
    )

    # Edita os dados de um cliente cadastrado
def editar_cliente(request, id):
    cliente = Cliente.objects.get(id=id)

    if request.method == 'POST':
        formulario = ClienteForm(request.POST, instance=cliente)

        if formulario.is_valid():
            formulario.save()
            return redirect('gerenciar_clientes')

    else:
        formulario = ClienteForm(instance=cliente)

    return render(
        request,
        'acervo/editar_cliente.html',
        {'formulario': formulario, 'cliente': cliente}
    )

    # Exclui um cliente cadastrado
def excluir_cliente(request, id):
    cliente = Cliente.objects.get(id=id)

    if request.method == 'POST':
        cliente.delete()
        return redirect('gerenciar_clientes')

    return render(
        request,
        'acervo/excluir_cliente.html',
        {'cliente': cliente}
    )

# Exibe todos os empréstimos cadastrados
def listar_emprestimos(request):
    emprestimos = Emprestimo.objects.all()

    return render(
        request,
        'acervo/lista_emprestimos.html',
        {'emprestimos': emprestimos}
    )


# Exibe e processa o formulário de cadastro de empréstimos
def cadastrar_emprestimo(request):
    if request.method == 'POST':
        formulario = EmprestimoForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('listar_emprestimos')

    else:
        formulario = EmprestimoForm()

    return render(
        request,
        'acervo/cadastrar_emprestimo.html',
        {'formulario': formulario}
    )

# Registra a devolução de um livro
def devolver_emprestimo(request, id):
    emprestimo = Emprestimo.objects.get(id=id)

    if request.method == 'POST':
        emprestimo.situacao = 'Devolvido'
        emprestimo.data_devolucao = timezone.localdate()
        emprestimo.save()

        return redirect('listar_emprestimos')

    return render(
        request,
        'acervo/devolver_emprestimo.html',
        {'emprestimo': emprestimo}
    )

# Exibe um relatório geral da biblioteca
def relatorio_biblioteca(request):

    total_livros = Livro.objects.count()

    total_exemplares = Livro.objects.aggregate(
        total=Sum('quantidade_total')
    )['total'] or 0

    exemplares_disponiveis = Livro.objects.aggregate(
        total=Sum('quantidade_disponivel')
    )['total'] or 0

    total_clientes = Cliente.objects.count()

    emprestimos_ativos = Emprestimo.objects.filter(
        situacao='Emprestado'
    ).count()

    emprestimos_devolvidos = Emprestimo.objects.filter(
        situacao='Devolvido'
    ).count()

    return render(
        request,
        'acervo/relatorio_biblioteca.html',
        {
            'total_livros': total_livros,
            'total_exemplares': total_exemplares,
            'exemplares_disponiveis': exemplares_disponiveis,
            'total_clientes': total_clientes,
            'emprestimos_ativos': emprestimos_ativos,
            'emprestimos_devolvidos': emprestimos_devolvidos,
        }
    )

# Disponibiliza os livros cadastrados pela API
@api_view(['GET'])
def api_listar_livros(request):

    livros = Livro.objects.all()

    serializer = LivroSerializer(livros, many=True)

    return Response(serializer.data)

# Consulta os dados de um livro específico pelo ID
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def api_detalhar_livro(request, id):
    livro = get_object_or_404(Livro, id=id)

    if request.method == 'DELETE':
        livro.delete()
        return Response(status=204)

    if request.method == 'GET':
        serializer = LivroSerializer(livro)
        return Response(serializer.data)

    serializer = LivroSerializer(
        livro,
        data=request.data,
        partial=(request.method == 'PATCH')
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)



# Permite cadastrar livros pela API
@api_view(['POST'])
def api_cadastrar_livro(request):

    serializer = LivroSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)
# Pesquisa livros na API externa Open Library
# Pesquisa livros na API externa Open Library
def pesquisar_open_library(request):
    termo = request.GET.get('q', '')
    resultados = []
    erro = ''

    if termo:
        url = 'https://openlibrary.org/search.json'

        try:
            resposta = requests.get(
                url,
                params={'title': termo},
                timeout=10
            )

            resposta.raise_for_status()

            dados = resposta.json()

            if not isinstance(dados, dict) or not isinstance(dados.get('docs'), list):
                raise ValueError('Formato de resposta inválido.')

            resultados = dados['docs'][:10]

        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 429:
                erro = 'Limite de pesquisas atingido. Tente novamente mais tarde.'
            else:
                erro = 'Não foi possível consultar a Open Library. Tente novamente.'

        except requests.exceptions.RequestException:
            erro = 'Não foi possível conectar à Open Library. Tente novamente.'

        except ValueError:
            erro = 'A API retornou uma resposta inválida.'

    return render(
        request,
        'acervo/pesquisar_open_library.html',
        {
            'resultados': resultados,
            'termo': termo,
            'erro': erro
        }
    )

# Prepara o cadastro de um livro encontrado na Open Library
def cadastrar_livro_open_library(request):

    if request.method == 'POST':
        formulario = LivroForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('gerenciar_livros')

    else:
        titulo = request.GET.get('titulo', '')
        autor = request.GET.get('autor', '')

        formulario = LivroForm(initial={
            'nome_livro': titulo,
            'autor': autor
        })

    return render(
        request,
        'acervo/cadastrar_livro.html',
        {'formulario': formulario}
    )