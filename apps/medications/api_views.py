from rest_framework import viewsets

from .models import Medication
from .serializers import MedicationSerializer


class MedicationViewSet(viewsets.ModelViewSet):
    """Medicamentos disponíveis para as receitas."""

    queryset = Medication.objects.all()
    serializer_class = MedicationSerializer
    search_fields = ['medication', 'brand']
    ordering_fields = ['medication', 'brand']
