from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


def validar_nao_vencido(valor):
    if valor < timezone.localdate():
        raise ValidationError("Não é possível cadastrar medicamento já vencido.")


class Medicamento(models.Model):
    nome = models.CharField(max_length=150)
    principio_ativo = models.CharField(max_length=150)
    laboratorio = models.CharField(max_length=150)
    preco = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"), message="O preço deve ser maior que 0.")],
    )
    estoque = models.PositiveIntegerField(default=0)
    exige_receita = models.BooleanField(default=False)
    validade = models.DateField(validators=[validar_nao_vencido])

    class Meta:
        ordering = ["nome"]
        verbose_name = "Medicamento"
        verbose_name_plural = "Medicamentos"

    def __str__(self):
        return self.nome
