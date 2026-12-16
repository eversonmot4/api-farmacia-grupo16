from django.urls import include, path
from rest_framework.routers import DefaultRouter

#ViewSets responsaveis pelas rotas
from .views import (
    MedicamentoViewSet,
    LaboratorioViewSet,
    ClienteViewSet,
    VendaViewSet,
)

router = DefaultRouter()
router.register("medicamentos", MedicamentoViewSet)
#novas entidades API
router.register("laboratorios", LaboratorioViewSet)
router.register("clientes", ClienteViewSet)
router.register("vendas", VendaViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
