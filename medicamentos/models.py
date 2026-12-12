from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


# Bloqueia medicamento vencido. Aceita validade igual a hoje, pois ainda está válido.
def validar_nao_vencido(valor):
    if valor < timezone.localdate():
        raise ValidationError("Não é possível cadastrar medicamento já vencido.")


class Laboratorio(models.Model):
    nome = models.CharField(max_length=120)
    # unique: o mesmo CNPJ não pode ser cadastrado duas vezes.
    # CharField e não número, para não perder o zero à esquerda.
    cnpj = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=15, blank=True)
    # Permite desativar o laboratório sem apagá-lo.
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Laboratório"
        verbose_name_plural = "Laboratórios"

    def __str__(self):
        return self.nome


class Cliente(models.Model):
    nome = models.CharField(max_length=120)
    # unique: cada pessoa tem um único CPF.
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
    # PROTECT: não deixa apagar um laboratório que ainda tem medicamentos.
    # related_name permite laboratorio.medicamentos.all().
    laboratorio = models.ForeignKey(
        Laboratorio,
        on_delete=models.PROTECT,
        related_name="medicamentos",
    )
    # DecimalField: dinheiro não pode ter erro de arredondamento como o float.
    preco = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"), message="O preço deve ser maior que 0.")],
    )
    # PositiveIntegerField: o estoque nunca fica negativo.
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
    # PROTECT: a venda é histórico, então não se apaga um medicamento já vendido.
    medicamento = models.ForeignKey(
        Medicamento, on_delete=models.PROTECT, related_name="vendas"
    )
    # Opcional: existe venda de balcão sem cadastro.
    # SET_NULL: se o cliente for apagado, a venda continua, só sem cliente.
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="compras",
    )
    # auto_now_add: a data é preenchida sozinha, o usuário não digita.
    data_venda = models.DateTimeField(auto_now_add=True)
    quantidade = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    # Guarda o valor da época da venda, que não muda se o preço mudar depois.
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