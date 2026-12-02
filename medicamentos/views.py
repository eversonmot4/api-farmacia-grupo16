from django.db import transaction
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from .models import Medicamento
from .serializers import MedicamentoSerializer, VenderSerializer


class MedicamentoViewSet(viewsets.ModelViewSet):
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        params = self.request.query_params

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
