# Biblioteca Digital

## Sobre o projeto

A Biblioteca Digital é um sistema web desenvolvido em Django e Python para auxiliar no gerenciamento de uma biblioteca. O sistema permite organizar livros, cadastrar clientes, controlar empréstimos e devoluções e acompanhar a disponibilidade do acervo.

## Acesso ao sistema

A aplicação está publicada e pode ser acessada pelo endereço:

https://alicesa.pythonanywhere.com/

## Funcionalidades

- Cadastro, edição, exclusão e consulta de livros.
- Pesquisa de livros por título ou autor.
- Paginação da lista de livros, exibindo até 10 livros por página.
- Cadastro e gerenciamento de clientes.
- Registro de empréstimos e devoluções.
- Controle automático da quantidade de exemplares disponíveis.
- Relatório geral da biblioteca.
- Pesquisa de livros na API externa Open Library.
- API REST própria para operações com livros.

## Tecnologias utilizadas

- Python
- Django
- Django REST Framework
- SQLite
- HTML
- CSS
- Open Library API
- Requests

## Como executar o projeto

1. Clone o repositório:

   ```bash
   git clone https://github.com/22501194/Biblioteca-Digital.git
   ```

2. Entre na pasta do projeto:

   ```bash
   cd Biblioteca-Digital
   ```

3. Crie e ative um ambiente virtual:

   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

4. Instale as dependências:

   ```bash
   py -m pip install -r requirements.txt
   ```

5. Execute as migrações:

   ```bash
   py manage.py migrate
   ```

6. Inicie o servidor:

   ```bash
   py manage.py runserver --insecure
   ```

7. Acesse o sistema pelo navegador em `http://127.0.0.1:8000/`.

## API REST

A aplicação possui uma API REST para gerenciamento de livros.


## Como executar os testes

Para executar os testes automatizados do sistema, utilize o comando:

```bash
py manage.py test acervo

| Método | Rota | Função |
|---|---|---|
| GET | `/api/livros/` | Listar livros |
| GET | `/api/livros/<id>/` | Consultar um livro |
| POST | `/api/cadastrar-livro/` | Cadastrar livro |
| PUT | `/api/livros/<id>/` | Atualizar livro |
| PATCH | `/api/livros/<id>/` | Atualizar parcialmente |
| DELETE | `/api/livros/<id>/` | Excluir livro |

### Documentação da API

A documentação detalhada dos endpoints está disponível em:

[Documentação da API](docs/api/API.md)

## API externa

O projeto utiliza a Open Library API para pesquisar livros por título e apresentar informações como nome, autor e ano de publicação. Os resultados podem ser utilizados para preencher o cadastro de livros.

## Testes e segurança

- Testes automatizados realizados com Django.
- Análise estática de código realizada com Bandit.
- Verificação de segurança da aplicação realizada com OWASP ZAP.

## Desenvolvedor

Projeto acadêmico individual desenvolvido como atividade da disciplina de Desenvolvimento Web.

## Status do projeto

Projeto acadêmico desenvolvido e publicado para avaliação da disciplina de Desenvolvimento Web.
