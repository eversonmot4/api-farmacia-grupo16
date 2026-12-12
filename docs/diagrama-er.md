# Diagrama ER

```mermaid
erDiagram
    LABORATORIO ||--o{ MEDICAMENTO : "fabrica (PROTECT)"
    MEDICAMENTO ||--o{ VENDA : "é vendido em (PROTECT)"
    CLIENTE |o--o{ VENDA : "compra (SET_NULL)"

    LABORATORIO {
        int id PK
        string nome
        string cnpj UK
        string telefone
        bool ativo
    }
    MEDICAMENTO {
        int id PK
        string nome
        string principio_ativo
        int laboratorio_id FK
        decimal preco
        int estoque
        bool exige_receita
        date validade
    }
    CLIENTE {
        int id PK
        string nome
        string cpf UK
        date data_nascimento
        string telefone
    }
    VENDA {
        int id PK
        int medicamento_id FK
        int cliente_id FK
        datetime data_venda
        int quantidade
        decimal valor_total
        string receita_numero
    }
```