from rest_framework import serializers

from .models import Medicamento


class MedicamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicamento
        fields = [
            "id",
            "nome",
            "principio_ativo",
            "laboratorio",
            "preco",
            "estoque",
            "exige_receita",
            "validade",
        ]
        extra_kwargs = {
            "preco": {"error_messages": {"min_value": "O preço deve ser maior que 0."}},
        }
