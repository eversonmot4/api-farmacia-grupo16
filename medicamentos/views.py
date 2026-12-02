from rest_framework import viewsets
from rest_framework.exceptions import ValidationError

from .models import Medicamento
from .serializers import MedicamentoSerializer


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
