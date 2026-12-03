API Farmácia — Grupo 16

1. Sobre o projeto

Este projeto consiste no desenvolvimento de uma API REST para o gerenciamento de medicamentos de uma farmácia.

A API permite cadastrar, consultar, atualizar e excluir medicamentos, além de realizar vendas e controlar a quantidade disponível no estoque.

O sistema também possui regras de validação para evitar o cadastro de medicamentos com preço inválido ou data de validade vencida, além de controlar a exigência de receitas médicas para determinados medicamentos.

2. Integrantes do grupo

Grupo: 16

3. Objetivo

O objetivo do projeto é desenvolver uma API que facilite o gerenciamento de medicamentos, permitindo organizar informações como nome, princípio ativo, laboratório, preço, estoque, necessidade de receita médica e data de validade.

4. Tecnologias utilizadas

As tecnologias e ferramentas utilizadas no desenvolvimento do projeto foram:

* Python: linguagem de programação utilizada no projeto.
* Django: framework utilizado para desenvolver a aplicação.
* Django REST Framework: ferramenta utilizada para criar a API REST.
* SQLite: banco de dados utilizado pelo projeto Django (padrão, sujeito à confirmação da configuração).
* GitHub: plataforma utilizada para armazenar o código e a documentação.

 ## 5. Instalação e execução

### Pré-requisitos

- Python instalado.
- Git instalado.

### Passo 1 — Clonar o repositório

```bash
git clone https://github.com/eversonmot4/api-farmacia-grupo16.git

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

## 8. Mini roteiro de execução

Para executar e testar a API Farmácia, siga estas etapas:

1. Abra o terminal na pasta principal do projeto.
2. Ative o ambiente virtual.
3. Instale as dependências, caso ainda não estejam instaladas.
4. Execute as migrações do banco de dados:

```bash
python manage.py migrate
```

5. Inicie o servidor Django:

```bash
python manage.py runserver
```

6. Acesse a API pelo navegador:

`http://127.0.0.1:8000/api/medicamentos/`

7. Utilize ferramentas como o navegador ou Postman para testar as operações GET, POST, PUT, PATCH e DELETE, além da operação de venda.

Para encerrar o servidor, pressione `CTRL + C` no terminal.
