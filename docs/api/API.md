# Documentação da API – Biblioteca Digital

## 1. Objetivo

A API da Biblioteca Digital permite realizar operações de consulta, cadastro, atualização e exclusão de livros. Os dados são enviados e recebidos no formato JSON.

## 2. Endpoints disponíveis

### Listar livros

- **Método:** GET
- **Endpoint:** `/api/livros/`
- **Descrição:** Retorna todos os livros cadastrados.

### Consultar um livro

- **Método:** GET
- **Endpoint:** `/api/livros/{id}/`
- **Descrição:** Retorna os dados de um livro específico pelo seu identificador.

### Cadastrar livro

- **Método:** POST
- **Endpoint:** `/api/cadastrar-livro/`
- **Descrição:** Cadastra um novo livro.

### Atualizar livro

- **Método:** PUT
- **Endpoint:** `/api/livros/{id}/`
- **Descrição:** Atualiza os dados de um livro existente.

### Atualizar parcialmente um livro

- **Método:** PATCH
- **Endpoint:** `/api/livros/{id}/`
- **Descrição:** Permite alterar apenas alguns campos do livro.

### Excluir livro

- **Método:** DELETE
- **Endpoint:** `/api/livros/{id}/`
- **Descrição:** Exclui um livro pelo seu identificador.

## 3. Exemplo de cadastro

**Requisição:**

POST `/api/cadastrar-livro/`

```json
{
    "nome_livro": "O Hobbit",
    "autor": "J. R. R. Tolkien",
    "categoria": "Fantasia",
    "quantidade_total": 3,
    "quantidade_disponivel": 3
}
```

**Resposta esperada:**

```json
{
    "id": 3,
    "nome_livro": "O Hobbit",
    "autor": "J. R. R. Tolkien",
    "categoria": "Fantasia",
    "quantidade_total": 3,
    "quantidade_disponivel": 3
}
```

## 4. Códigos de resposta HTTP

- **200 OK:** operação realizada com sucesso.
- **201 Created:** livro cadastrado com sucesso.
- **204 No Content:** livro excluído com sucesso.
- **400 Bad Request:** dados enviados inválidos.
- **404 Not Found:** livro não encontrado.

## 5. Formato dos dados

A API utiliza JSON para receber e retornar informações.

## 6. Endereço da aplicação

https://alicesa.pythonanywhere.com/

## 7. Testes

Os endpoints de consulta e cadastro foram testados na aplicação publicada. O cadastro foi confirmado com a resposta HTTP 201 Created, e o livro cadastrado apareceu na listagem do sistema.