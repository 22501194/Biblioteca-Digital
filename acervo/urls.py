
from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_livros, name='listar_livros'),
    path('cadastrar/', views.cadastrar_livro, name='cadastrar_livro'),
    path('gerenciar-livros/', views.gerenciar_livros, name='gerenciar_livros'),
    path('editar-livro/<int:id>/', views.editar_livro, name='editar_livro'),
    path('excluir-livro/<int:id>/', views.excluir_livro, name='excluir_livro'),
    path('clientes/', views.listar_clientes, name='listar_clientes'),
    path('cadastrar-cliente/', views.cadastrar_cliente, name='cadastrar_cliente'),
    path('gerenciar-clientes/', views.gerenciar_clientes, name='gerenciar_clientes'),
    path('editar-cliente/<int:id>/', views.editar_cliente, name='editar_cliente'),
    path('excluir-cliente/<int:id>/', views.excluir_cliente, name='excluir_cliente'),
    path('emprestimos/', views.listar_emprestimos, name='listar_emprestimos'),
    path('cadastrar-emprestimo/', views.cadastrar_emprestimo, name='cadastrar_emprestimo'),
    path('devolver-emprestimo/<int:id>/', views.devolver_emprestimo, name='devolver_emprestimo'),
    path('relatorio/', views.relatorio_biblioteca,name='relatorio_biblioteca'),
    path('api/livros/', views.api_listar_livros, name='api_listar_livros'),
    path('api/livros/<int:id>/',  views.api_detalhar_livro, name='api_detalhar_livro'),
    path('api/cadastrar-livro/', views.api_cadastrar_livro,name= 'api_cadastrar_livro'),
    path('pesquisar-open-library/', views.pesquisar_open_library, name='pesquisar_open_library'),
    path('cadastrar-livro-open-library/', views.cadastrar_livro_open_library, name='cadastrar_livro_open_library'),

]