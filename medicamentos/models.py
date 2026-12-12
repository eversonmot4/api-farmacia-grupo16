from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


def validar_nao_vencido(valor):
    if valor < timezone.localdate():
        raise ValidationError("Não é possível cadastrar medicamento já vencido.")


class Laboratorio(models.Model):
    nome = models.CharField(max_length=120)
    cnpj = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=15, blank=True)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Laboratório"
        verbose_name_plural = "Laboratórios"

    def __str__(self):
        return self.nome


class Cliente(models.Model):
    nome = models.CharField(max_length=120)
    cpf = models.CharField(max_length=11, unique=True)
    data_nascimento = models.DateField()
    telefone = models.CharField(max_length=15, blank=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

    def __str__(self):
        return self.nome


class Medicamento(models.Model):
    nome = models.CharField(max_length=150)
    principio_ativo = models.CharField(max_length=150)
    laboratorio = models.ForeignKey(
        Laboratorio,
        on_delete=models.PROTECT,
        related_name="medicamentos",
    )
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


class Venda(models.Model):
    medicamento = models.ForeignKey(
        Medicamento, on_delete=models.PROTECT, related_name="vendas"
    )
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="compras",
    )
    data_venda = models.DateTimeField(auto_now_add=True)
    quantidade = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    valor_total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    receita_numero = models.CharField(max_length=30, blank=True)

    class Meta:
        ordering = ["-data_venda"]
        verbose_name = "Venda"
        verbose_name_plural = "Vendas"

    def __str__(self):
        return f"Venda #{self.pk} - {self.medicamento}"