from django.db import transaction
from django.db.models import ProtectedError
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError, APIException
from rest_framework.response import Response

# Modelos utilizados pelas rotas da API
from .models import Medicamento, Laboratorio, Cliente, Venda

# Serializers responsáveis pelos dados de cada entidade
from .serializers import (
    MedicamentoSerializer,
    VenderSerializer,
    LaboratorioSerializer,
    ClienteSerializer,
    VendaSerializer,
)
class ConflitoExclusao(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "Não é possível excluir este registro porque existem dados vinculados."
    default_code = "conflito_exclusao"

class MedicamentoViewSet(viewsets.ModelViewSet):
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer
    # Trata tentativas de excluir medicamentos vinculados a vendas
    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise ConflitoExclusao(
                "Não é possível excluir este medicamento porque existem vendas vinculadas."
            )

    def get_queryset(self):
        queryset = super().get_queryset()
        params = self.request.query_params

    #filtra medicamentos pelo ID do laboratório
        laboratorio = params.get("laboratorio")

        if laboratorio:
            if not laboratorio.isdigit():
                raise ValidationError({
                    "laboratorio": "Informe um ID válido."
                })

            queryset = queryset.filter(laboratorio_id=laboratorio)

        exige_receita = params.get("exige_receita")
        if exige_receita is not None:
            valor = exige_receita.strip().lower()
            if valor in ("true", "1"):
                queryset = queryset.filter(exige_receita=True)
            elif valor in ("false", "0"):
                queryset = queryset.filter(exige_receita=False)
            else:
                raise ValidationError({"exige_receita": "Use true ou false."})

        principio_ativo = params.get("principio_ativo")
        if principio_ativo:
            queryset = queryset.filter(principio_ativo__icontains=principio_ativo.strip())

        return queryset

    @action(detail=True, methods=["post"])
    def vender(self, request, pk=None):
        entrada = VenderSerializer(data=request.data)
        entrada.is_valid(raise_exception=True)
        quantidade = entrada.validated_data["quantidade"]
        receita_numero = entrada.validated_data.get("receita_numero", "").strip()

        medicamento = self.get_object()

        with transaction.atomic():
            medicamento = Medicamento.objects.select_for_update().get(pk=medicamento.pk)

            if medicamento.exige_receita and not receita_numero:
                return Response(
                    {"receita_numero": ["Este medicamento exige receita."]},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if medicamento.estoque < quantidade:
                return Response(
                    {"detail": f"Estoque insuficiente. Disponível: {medicamento.estoque}."},
                    status=status.HTTP_409_CONFLICT,
                )

            medicamento.estoque -= quantidade
            medicamento.save(update_fields=["estoque"])

        return Response(MedicamentoSerializer(medicamento).data, status=status.HTTP_200_OK)

#ViewSet responsavel pelas operaçoes de Laboratório
class LaboratorioViewSet(viewsets.ModelViewSet):
    queryset = Laboratorio.objects.all()
    serializer_class = LaboratorioSerializer


    #impede excluir laboratórios vinculados a medicamentos
    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise ConflitoExclusao(
                "Não é possível excluir este laboratório porque existem medicamentos vinculados."
            )

# ViewSet responsável pelas operações de Cliente
class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


# ViewSet responsável pelas operações de Venda
class VendaViewSet(viewsets.ModelViewSet):
    queryset = Venda.objects.all()
    serializer_class = VendaSerializer

    # Valida e registra uma nova venda
    def perform_create(self, serializer):
        dados = serializer.validated_data

        medicamento = dados["medicamento"]
        quantidade = dados["quantidade"]
        receita_numero = dados.get("receita_numero", "").strip()

        with transaction.atomic():
            # Bloqueia o medicamento durante a operação
            medicamento = Medicamento.objects.select_for_update().get(
                pk=medicamento.pk
            )

            # Verifica a necessidade de receita
            if medicamento.exige_receita and not receita_numero:
                raise ValidationError({
                    "receita_numero": "Este medicamento exige receita."
                })

            # Verifica o estoque disponível
            if medicamento.estoque < quantidade:
                raise ConflitoExclusao(
                    "Estoque insuficiente para realizar a venda."
                )

            # Calcula o valor e atualiza o estoque
            valor_total = medicamento.preco * quantidade
            medicamento.estoque -= quantidade
            medicamento.save(update_fields=["estoque"])

            # Registra a venda no banco de dados
            serializer.save(
                medicamento=medicamento,
                valor_total=valor_total
            )