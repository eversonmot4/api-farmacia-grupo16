# Diagrama ER

```mermaid
erDiagram
    LABORATORIO ||--o{ MEDICAMENTO : "fabrica"
    CLIENTE ||--o{ VENDA : "realiza"
    MEDICAMENTO ||--o{ VENDA : "aparece em"

    LABORATORIO {
        bigint id PK
        string nome
        string cnpj UK
        string telefone
        string email
    }
    CLIENTE {
        bigint id PK
        string nome
        string cpf UK
        string email UK
        date data_nascimento
    }
    MEDICAMENTO {
        bigint id PK
        string nome
        string principio_ativo
        bigint laboratorio_id FK
        decimal preco
        int estoque
        boolean exige_receita
        date validade
    }
    VENDA {
        bigint id PK
        string codigo UK
        bigint cliente_id FK
        bigint medicamento_id FK
        int quantidade
        decimal valor_total
        datetime data_venda
        string receita_numero
    }
```