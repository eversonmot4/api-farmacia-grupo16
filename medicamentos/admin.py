from django.contrib import admin

from .models import Cliente, Laboratorio, Medicamento, Venda


@admin.register(Laboratorio)
class LaboratorioAdmin(admin.ModelAdmin):
    list_display = ("nome", "cnpj", "telefone", "email")
    list_filter = ("nome",)
    search_fields = ("nome", "cnpj")


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nome", "cpf", "email", "data_nascimento")
    list_filter = ("data_nascimento",)
    search_fields = ("nome", "cpf", "email")


@admin.register(Medicamento)
class MedicamentoAdmin(admin.ModelAdmin):
    list_display = ("nome", "principio_ativo", "laboratorio", "preco", "estoque", "exige_receita", "validade")
    list_filter = ("exige_receita", "laboratorio")
    search_fields = ("nome", "principio_ativo")


@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ("codigo", "cliente", "medicamento", "quantidade", "valor_total", "data_venda")
    list_filter = ("data_venda", "medicamento")
    search_fields = ("codigo", "cliente__nome", "medicamento__nome")
