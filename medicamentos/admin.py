from django.contrib import admin

from .models import Cliente, Laboratorio, Medicamento, Venda


# Sem o registro, o model não aparece no painel /admin/.
# O enunciado exige as 3 entidades novas lá, para cadastrar e testar sem criar telas.
@admin.register(Laboratorio)
class LaboratorioAdmin(admin.ModelAdmin):
    # Mostra na lista os dados que identificam o laboratório, sem abrir o registro.
    list_display = ("nome", "cnpj", "telefone", "ativo")
    # Filtro por "ativo" para separar os laboratórios em uso dos desativados.
    list_filter = ("ativo",)
    # Busca por nome e CNPJ, as formas de procurar um fabricante.
    search_fields = ("nome", "cnpj")


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nome", "cpf", "data_nascimento", "telefone")
    # Data de nascimento é o único campo com valores agrupáveis (nome e CPF são únicos demais).
    list_filter = ("data_nascimento",)
    # Busca por nome e CPF, as formas de localizar um cliente.
    search_fields = ("nome", "cpf")


@admin.register(Medicamento)
class MedicamentoAdmin(admin.ModelAdmin):
    list_display = ("nome", "principio_ativo", "laboratorio", "preco", "estoque", "exige_receita", "validade")
    # Filtra por receita e por laboratório, os dois recortes mais usados na farmácia.
    list_filter = ("exige_receita", "laboratorio")
    # "laboratorio__nome" busca pelo nome do laboratório relacionado.
    # Sem isso, a busca olharia só o id da chave estrangeira.
    search_fields = ("nome", "principio_ativo", "laboratorio__nome")


@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    # A venda não tem nome próprio, então o id e o medicamento é que a identificam.
    list_display = ("id", "medicamento", "cliente", "quantidade", "valor_total", "data_venda")
    # Filtra por período (data) e pelo que mais saiu (medicamento).
    list_filter = ("data_venda", "medicamento")
    # Busca a venda pelo medicamento, pelo cliente ou pelo número da receita.
    search_fields = ("medicamento__nome", "cliente__nome", "receita_numero")