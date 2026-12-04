# API Farmácia — Grupo 16

## 1. Sobre o projeto

Este projeto consiste no desenvolvimento de uma API REST para o gerenciamento de medicamentos de uma farmácia.

A API permite cadastrar, consultar, atualizar e excluir medicamentos, além de realizar vendas e controlar a quantidade disponível no estoque.

O sistema também possui regras de validação para evitar o cadastro de medicamentos com preço inválido ou data de validade vencida, além de controlar a exigência de receitas médicas para determinados medicamentos.

## 2. Integrantes do grupo

Grupo: 16
- Evelyn Lopes Carvalho - [GitHub](https://github.com/evecarvalhov)
- Mateus Raniery de Sousa Campos - [GitHub](https://github.com/MateusCampos30)
- Pedro da Cunha Soares - [GitHub](https://github.com/devPedro17)
- Everson Borges Mota - [GitHub](https://github.com/eversonmot4)

## 3. Objetivo

O objetivo do projeto é desenvolver uma API que facilite o gerenciamento de medicamentos, permitindo organizar informações como nome, princípio ativo, laboratório, preço, estoque, necessidade de receita médica e data de validade.

## 4. Tecnologias utilizadas

As tecnologias e ferramentas utilizadas no desenvolvimento do projeto foram:

* Python: linguagem de programação utilizada no projeto.
* Django: framework utilizado para desenvolver a aplicação.
* Django REST Framework: ferramenta utilizada para criar a API REST.
* SQLite: banco de dados utilizado pelo projeto Django.
* GitHub: plataforma utilizada para armazenar o código e a documentação.

## 5. Instalação e execução

### Pré-requisitos

- Python instalado.
- Git instalado.

### Passo 1 — Clonar o repositório

```bash
git clone https://github.com/eversonmot4/api-farmacia-grupo16.git
```

### Passo 2 — Entrar na pasta do projeto

```bash
cd api-farmacia-grupo16
```

### Passo 3 — Criar o ambiente virtual

```bash
python -m venv venv
```

### Passo 4 — Ativar o ambiente virtual

No Windows:

```bash
venv\Scripts\activate
```

### Passo 5 — Instalar as dependências

```bash
pip install -r requirements.txt
```

### Passo 6 — Preparar o banco de dados

```bash
python manage.py migrate
```

### Passo 7 — Executar o servidor

```bash
python manage.py runserver
```

Após iniciar o servidor, acesse:

http://127.0.0.1:8000/api/medicamentos/

A API estará disponível para receber requisições.

## 6. Endpoints da API

A API disponibiliza os seguintes endpoints para o gerenciamento de medicamentos:

| Método HTTP | Endpoint | Descrição |
|---|---|---|
| GET | `/api/medicamentos/` | Lista todos os medicamentos cadastrados. |
| POST | `/api/medicamentos/` | Cadastra um novo medicamento. |
| GET | `/api/medicamentos/{id}/` | Consulta um medicamento específico. |
| PUT | `/api/medicamentos/{id}/` | Atualiza todos os dados de um medicamento. |
| PATCH | `/api/medicamentos/{id}/` | Atualiza parcialmente os dados de um medicamento. |
| DELETE | `/api/medicamentos/{id}/` | Exclui um medicamento. |
| POST | `/api/medicamentos/{id}/vender/` | Realiza a venda de um medicamento e atualiza o estoque. |

### Filtros disponíveis

A API permite filtrar os medicamentos por:

- `exige_receita`: filtra medicamentos que exigem ou não receita médica.
- `principio_ativo`: pesquisa medicamentos pelo princípio ativo.

Exemplos:

- `/api/medicamentos/?exige_receita=true`
- `/api/medicamentos/?exige_receita=false`
- `/api/medicamentos/?principio_ativo=dipirona`

## 7. Exemplos de requisições JSON

### 7.1. Cadastrar medicamento — POST

**Endpoint:** `/api/medicamentos/`

```json
{
  "nome": "Dipirona",
  "principio_ativo": "Dipirona Sódica",
  "laboratorio": "Medley",
  "preco": "12.50",
  "estoque": 100,
  "exige_receita": false,
  "validade": "2027-12-31"
}
```

### 7.2. Consultar medicamentos — GET

**Endpoint:** `/api/medicamentos/`

Não é necessário enviar JSON no corpo da requisição.

### 7.3. Consultar medicamento específico — GET

**Endpoint:** `/api/medicamentos/1/`

Não é necessário enviar JSON no corpo da requisição.

### 7.4. Atualizar medicamento — PUT

**Endpoint:** `/api/medicamentos/1/`

```json
{
  "nome": "Dipirona",
  "principio_ativo": "Dipirona Sódica",
  "laboratorio": "Medley",
  "preco": "15.00",
  "estoque": 80,
  "exige_receita": false,
  "validade": "2027-12-31"
}
```

### 7.5. Atualizar parcialmente — PATCH

**Endpoint:** `/api/medicamentos/1/`

```json
{
  "preco": "14.00"
}
```

### 7.6. Excluir medicamento — DELETE

**Endpoint:** `/api/medicamentos/1/`

Não é necessário enviar JSON no corpo da requisição.

### 7.7. Realizar venda — POST

**Endpoint:** `/api/medicamentos/1/vender/`

```json
{
  "quantidade": 2,
  "receita_numero": "123456"
}
```

O campo `receita_numero` deve ser informado quando o medicamento exigir receita médica.


## 8. Regras de validação

A API possui regras para garantir a integridade dos dados e o controle correto do estoque:

- **Preço:** deve ser maior que zero.
- **Data de validade:** não é permitido cadastrar medicamentos com data de validade vencida.
- **Estoque:** deve ser um número inteiro igual ou maior que zero.
- **Quantidade da venda:** deve ser um número inteiro maior que zero.
- **Receita médica:** medicamentos que exigem receita precisam receber o número da receita durante a venda.
- **Controle de estoque:** não é permitido realizar uma venda com quantidade superior à disponível no estoque.

### Respostas de erro

- **400 Bad Request:** ocorre quando os dados enviados são inválidos ou quando falta o número da receita obrigatória.
- **409 Conflict:** ocorre quando não há estoque suficiente para realizar a venda.

## 9. Mini roteiro de execução

1. Clonar o repositório do projeto.
2. Entrar na pasta da aplicação.
3. Criar e ativar o ambiente virtual.
4. Instalar as dependências utilizando o arquivo `requirements.txt`.
5. Executar as migrações do banco de dados.
6. Iniciar o servidor Django.
7. Acessar `http://127.0.0.1:8000/api/medicamentos/`.
8. Demonstrar as operações de cadastro, consulta, atualização, exclusão e venda de medicamentos.

## 10. Mini roteiro de apresentação

Nosso projeto é uma API REST desenvolvida para o gerenciamento de medicamentos de uma farmácia.

A aplicação foi construída utilizando Python, Django e Django REST Framework, com o banco de dados SQLite.

A API permite cadastrar, consultar, atualizar e excluir medicamentos, além de realizar vendas e controlar automaticamente a quantidade disponível no estoque.

Também foram implementadas regras de validação, como impedir preços inválidos, datas de validade vencidas e vendas sem estoque suficiente.

Além disso, o sistema verifica a necessidade de receita médica para determinados medicamentos.

O objetivo principal é facilitar o gerenciamento dos medicamentos e garantir maior organização e controle das informações de uma farmácia.
