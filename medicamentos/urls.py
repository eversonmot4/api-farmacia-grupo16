from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import MedicamentoViewSet

router = DefaultRouter()
router.register("medicamentos", MedicamentoViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
