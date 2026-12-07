from rest_framework import viewsets

from .models import MedicalHistory
from .serializers import MedicalHistorySerializer


class MedicalHistoryViewSet(viewsets.ModelViewSet):
    """Históricos médicos (alergias e histórico familiar) dos pacientes."""

    queryset = MedicalHistory.objects.all()
    serializer_class = MedicalHistorySerializer
    search_fields = ['patient_name']
    ordering_fields = ['id', 'patient_name']
