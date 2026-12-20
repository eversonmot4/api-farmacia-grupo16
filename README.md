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

## 4. Tecnologias

- Python 3
- Django 6.1 + Django REST Framework 3.18
- MySQL 8.4 (via Docker Compose) — *utilizada no lugar da 8.0 porque o Django 6.1 exige MySQL 8.4 ou superior (`NotSupportedError` em versões anteriores)*
- `mysqlclient` e `python-dotenv`

## 5. Como rodar do zero

### 5.1 Pré-requisitos
- Git, Python 3 e Docker Desktop (Windows) ou Docker + Docker Compose (Linux).
- **Observação para Linux** (no Windows o `mysqlclient` já instala pré-compilado, sem precisar de pacotes extras):
  - **Garuda / Arch Linux:** `sudo pacman -S base-devel mariadb-libs pkgconf`
  - **Ubuntu / Debian:** `sudo apt install pkg-config default-libmysqlclient-dev build-essential`

### 5.2 Passo a passo

1. **Clonar o repositório**
   ```bash
   git clone https://github.com/eversonmot4/api-farmacia-grupo16.git
   cd api-farmacia-grupo16
   ```

2. **Configurar as variáveis de ambiente**
   ```bash
   copy .env.example .env        # garuda linux: cp .env.example .env
   ```
   *(Edite o arquivo `.env` e defina senhas próprias, mantendo `DB_PASSWORD` igual a `MYSQL_PASSWORD`.)*

3. **Subir o banco MySQL no Docker e aguardar o status `healthy`**
   ```bash
   docker compose up -d
   docker compose ps
   ```

4. **Criar e ativar o ambiente virtual**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate         # garuda linux: source .venv/bin/activate
   ```

5. **Instalar as dependências**
   ```bash
   pip install -r requirements.txt
   ```

6. **Aplicar as migrations**
   ```bash
   python manage.py migrate
   ```

7. **Criar o superusuário (para acessar o `/admin/`)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Iniciar o servidor**
   ```bash
   python manage.py runserver
   ```

- **API:** `http://127.0.0.1:8000/api/`
- **Admin:** `http://127.0.0.1:8000/admin/`
- **Rodar os testes automatizados:** `python manage.py test`

### 5.3 Conexão e Diagrama no DBeaver

![Conexão e Tabelas no DBeaver](docs/dbeaver-conexao.png)
![Diagrama ER no DBeaver](docs/dbeaver-diagrama.png)

### 5.4. Novas entidades do sistema

Nesta segunda etapa, foram adicionadas três novas entidades ao projeto, ampliando as funcionalidades da API e permitindo um gerenciamento mais completo das operações de uma farmácia.

Laboratorio

Responsável por armazenar os dados dos fabricantes dos medicamentos.

Campos:

* id: identificador do laboratório.
* nome: nome do laboratório.
* cnpj: CNPJ único do laboratório.
* telefone: telefone para contato.
* ativo: indica se o laboratório está ativo.

Cliente

Responsável por armazenar as informações dos clientes da farmácia.

Campos:

* id: identificador do cliente.
* nome: nome completo.
* cpf: CPF único do cliente.
* data_nascimento: data de nascimento.
* telefone: telefone para contato.

Venda

Responsável por registrar as vendas realizadas na farmácia.

Campos:

* id: identificador da venda.
* medicamento: medicamento relacionado à venda.
* cliente: cliente relacionado à venda, quando informado.
* data_venda: data e horário em que a venda foi realizada.
* quantidade: quantidade de unidades vendidas.
* valor_total: valor total da venda.
* receita_numero: número da receita médica, quando necessário.

### 5.5. Relacionamentos entre as entidades

As entidades foram relacionadas utilizando chaves estrangeiras (ForeignKey), permitindo organizar os dados e manter a integridade do banco de dados.

Os relacionamentos são:

* Um laboratório pode estar relacionado a vários medicamentos.
* Cada medicamento pertence a um laboratório.
* Um cliente pode realizar várias compras.
* Uma venda pode estar relacionada a um cliente, mas também pode ser registrada sem essa informação.
* Uma venda está sempre relacionada a um medicamento.

Regras de exclusão

Para preservar os registros e evitar perda de informações, foram utilizadas duas regras:

* PROTECT: impede a exclusão de um laboratório que possui medicamentos cadastrados e de um medicamento que possui vendas registradas.
* SET_NULL: permite excluir um cliente sem apagar o histórico das vendas realizadas.

Essas regras ajudam a manter a integridade dos dados e preservar o histórico de operações da farmácia.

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
  "laboratorio": 1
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
  "laboratorio": 1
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
  “cliente”: 1,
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

9. Endpoints das novas entidades

Além dos endpoints de medicamentos, a API também possui rotas para o gerenciamento de laboratórios e clientes, além da consulta das vendas realizadas.

9.1. Laboratórios

Método	Rota	Descrição
GET	/api/laboratorios/	Lista os laboratórios cadastrados.
POST	/api/laboratorios/	Cadastra um novo laboratório.
GET	/api/laboratorios/{id}/	Consulta um laboratório específico.
PUT	/api/laboratorios/{id}/	Atualiza todos os dados do laboratório.
PATCH	/api/laboratorios/{id}/	Atualiza parcialmente os dados.
DELETE	/api/laboratorios/{id}/	Exclui um laboratório, caso não esteja vinculado a medicamentos.

9.2. Clientes

Método	Rota	Descrição
GET	/api/clientes/	Lista os clientes cadastrados.
POST	/api/clientes/	Cadastra um novo cliente.
GET	/api/clientes/{id}/	Consulta um cliente específico.
PUT	/api/clientes/{id}/	Atualiza todos os dados do cliente.
PATCH	/api/clientes/{id}/	Atualiza parcialmente os dados.
DELETE	/api/clientes/{id}/	Exclui um cliente.

9.3. Vendas

Método	Rota	Descrição
GET	/api/vendas/	Consulta o histórico de vendas realizadas.
POST	/api/medicamentos/{id}/vender/	Realiza a venda de um medicamento e registra a operação.

9.4. Resumo de medicamentos

Método	Rota	Descrição
GET	/api/medicamentos/resumo/	Retorna informações resumidas sobre os medicamentos e o estoque.

10. Filtros da API

A API permite filtrar os medicamentos utilizando parâmetros na URL.

Parâmetro	Exemplo	Descrição
exige_receita	/api/medicamentos/?exige_receita=true	Retorna medicamentos que exigem receita médica.
principio_ativo	/api/medicamentos/?principio_ativo=dipirona	Busca medicamentos pelo princípio ativo.
laboratorio	/api/medicamentos/?laboratorio=1	Filtra medicamentos pelo ID do laboratório.

11. Exemplos JSON das novas entidades

11.1. Cadastro de laboratório

POST /api/laboratorios/

{
  "nome": "Medley",
  "cnpj": "12345678000199",
  "telefone": "11999999999",
  "ativo": true
}

11.2. Cadastro de cliente

POST /api/clientes/

{
  "nome": "João da Silva",
  "cpf": "12345678901",
  "data_nascimento": "2000-05-15",
  "telefone": "11999999999"
}

11.3. Consulta do histórico de vendas

GET /api/vendas/

A consulta retorna as vendas registradas no sistema, incluindo informações como medicamento, cliente, quantidade, data da venda e valor total.

11.4. Resumo de medicamentos

GET /api/medicamentos/resumo/

Retorna informações gerais sobre a quantidade de medicamentos cadastrados e o total disponível em estoque.

12. Respostas e códigos HTTP

A API utiliza códigos HTTP para informar o resultado das operações.

Código	Significado	Situação
200	OK	Consulta ou atualização realizada com sucesso.
201	Created	Cadastro realizado com sucesso.
204	No Content	Exclusão realizada com sucesso.
400	Bad Request	Dados inválidos ou informações obrigatórias ausentes.
404	Not Found	Registro não encontrado.
405	Method Not Allowed	Método HTTP não permitido para aquela rota.
409	Conflict	Operação não permitida por conflito, como estoque insuficiente ou exclusão de laboratório vinculado a medicamentos.

13. Como executar os testes

O projeto possui testes automatizados para verificar o funcionamento da API e suas principais regras de negócio.

Para executar os testes, abra o terminal na pasta do projeto e utilize o comando:

python manage.py test

O Django irá preparar o banco de dados de testes, executar os testes automatizados e apresentar o resultado no terminal.

13.1. Principais cenários testados

Os testes verificam situações como:

* Cadastro e consulta de medicamentos.
* Cadastro e consulta de laboratórios e clientes.
* Validação de CNPJ duplicado.
* Verificação dos relacionamentos entre medicamentos, laboratórios, clientes e vendas.
* Realização de vendas e atualização automática do estoque.
* Cálculo do valor total de uma venda.
* Impedimento de vendas com estoque insuficiente.
* Tratamento de clientes inexistentes.
* Impedimento de exclusão de registros que estejam protegidos por relacionamentos.
* Consulta do histórico de vendas.
* Consulta do resumo de medicamentos e estoque.
* Verificação de métodos HTTP não permitidos.

13.2. Verificação das migrations

Para verificar se existem alterações nos modelos que ainda precisam gerar migrations, execute:

python manage.py makemigrations --check

Se não houver alterações pendentes, o Django informará que não existem novas migrations para criar.

14. Considerações finais

A API Farmácia — Grupo 16 foi desenvolvida para organizar o gerenciamento de medicamentos, laboratórios, clientes e vendas.

O projeto utiliza Django REST Framework para disponibilizar os recursos por meio de uma API REST, MySQL para armazenamento dos dados e Docker para facilitar a configuração do banco de dados.

A documentação apresenta as instruções de instalação, execução, endpoints, exemplos de requisições e testes, facilitando a utilização e a avaliação do projeto.
