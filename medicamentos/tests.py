from django.test import TestCase
from datetime import date, timedelta
from decimal import Decimal

from rest_framework import status
from rest_framework.test import APIClient

from .models import Laboratorio, Medicamento


class MedicamentoAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.validade_futura = date.today() + timedelta(days=180)

        #Cria um laboratório para os medicamentos dos testes
        self.laboratorio = Laboratorio.objects.create(
            nome="Laboratório de Teste",
            cnpj="12345678000191",
            telefone="(99) 99999-9999",
            ativo=True,
      )
        self.med_controlado = Medicamento.objects.create(
            nome="Amoxicilina 500mg",
            principio_ativo="Amoxicilina",
            laboratorio=self.laboratorio,
            preco=Decimal("35.90"),
            estoque=10,
            exige_receita=True,
            validade=self.validade_futura,
        )
        self.med_livre = Medicamento.objects.create(
            nome="Dipirona 500mg",
            principio_ativo="Dipirona Sódica",
            laboratorio=self.laboratorio,
            preco=Decimal("12.50"),
            estoque=5,
            exige_receita=False,
            validade=self.validade_futura,
        )

    def test_filtrar_por_exige_receita(self):
        response = self.client.get("/api/medicamentos/?exige_receita=true")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["nome"], "Amoxicilina 500mg")

    def test_vender_exige_receita_retorna_400_sem_receita(self):
        url = f"/api/medicamentos/{self.med_controlado.id}/vender/"
        response = self.client.post(url, {"quantidade": 1}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_vender_estoque_insuficiente_retorna_409(self):
        url = f"/api/medicamentos/{self.med_livre.id}/vender/"
        response = self.client.post(url, {"quantidade": 99}, format="json")
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)

    def test_vender_com_sucesso_baixa_estoque(self):
        url = f"/api/medicamentos/{self.med_controlado.id}/vender/"
        response = self.client.post(
            url,
            {"quantidade": 2, "receita_numero": "RX-12345"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.med_controlado.refresh_from_db()
        self.assertEqual(self.med_controlado.estoque, 8)
    
    def test_filtrar_por_principio_ativo(self):
        response = self.client.get("/api/medicamentos/?principio_ativo=Dipirona")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["nome"], "Dipirona 500mg")

    def test_vender_com_quantidade_zero_retorna_400(self):
        url = f"/api/medicamentos/{self.med_livre.id}/vender/"
        response = self.client.post(
            url,
            {"quantidade": 0},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_vender_com_quantidade_negativa_retorna_400(self):
        url = f"/api/medicamentos/{self.med_livre.id}/vender/"
        response = self.client.post(
            url,
            {"quantidade": -2},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_vender_com_receita_em_branco_retorna_400(self):
        url = f"/api/medicamentos/{self.med_controlado.id}/vender/"
        response = self.client.post(
            url,
            {"quantidade": 1, "receita_numero": "   "},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_cadastrar_medicamento_com_preco_zero_retorna_400(self):
        response = self.client.post(
            "/api/medicamentos/",
            {
               "nome": "Paracetamol",
               "principio_ativo": "Paracetamol",
               "laboratorio": self.laboratorio.id,
               "preco": "0.00",
               "estoque": 10,
               "exige_receita": False,
               "validade": self.validade_futura,
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)  

    def test_cadastrar_medicamento_com_validade_vencida_retorna_400(self):
        validade_vencida = date.today() - timedelta(days=1)
        response = self.client.post(
            "/api/medicamentos/",
          {
              "nome": "Medicamento Vencido",
              "principio_ativo": "Substância teste",
              "laboratorio": self.laboratorio.id,
              "preco": "15.00",
              "estoque": 10,
              "exige_receita": False,
              "validade": validade_vencida,
           },
           format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)    

    def test_filtrar_por_exige_receita_com_valor_invalido_retorna_400(self):
        response = self.client.get(
            "/api/medicamentos/?exige_receita=talvez"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_vender_medicamento_inexistente_retorna_404(self):
        response = self.client.post(
            "/api/medicamentos/9999/vender/",
            {"quantidade": 1},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)