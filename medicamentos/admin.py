from django.contrib import admin

from .models import Medicamento


@admin.register(Medicamento)
class MedicamentoAdmin(admin.ModelAdmin):
    list_display = ("nome", "principio_ativo", "laboratorio", "preco", "estoque", "exige_receita", "validade")
    list_filter = ("exige_receita", "laboratorio")
    search_fields = ("nome", "principio_ativo")
