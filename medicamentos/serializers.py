from rest_framework import serializers

from .models import Medicamento, Laboratorio, Cliente, Venda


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


class VenderSerializer(serializers.Serializer):
    quantidade = serializers.IntegerField(min_value=1)
    receita_numero = serializers.CharField(required=False, allow_blank=True)


class LaboratorioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laboratorio
        fields = ["id", "nome", "cnpj", "telefone", "ativo"]
        read_only_fields = ["id"]


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ["id", "nome", "cpf", "data_nascimento", "telefone"]
        read_only_fields = ["id"]


class VendaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venda
        fields = [
            "id",
            "medicamento",
            "cliente",
            "data_venda",
            "quantidade",
            "valor_total",
            "receita_numero",
        ]
        read_only_fields = ["id", "data_venda", "valor_total"]