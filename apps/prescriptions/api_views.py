from rest_framework import viewsets

from .models import Prescription
from .serializers import PrescriptionSerializer


class PrescriptionViewSet(viewsets.ModelViewSet):
    """Receitas emitidas nas consultas."""

    # mais recentes primeiro; no mesmo dia, desempata pelo número (senão o Oracle devolve em qualquer ordem)
    queryset = Prescription.objects.select_related('patient', 'doctor').order_by('-issue_date', '-id')
    serializer_class = PrescriptionSerializer
    search_fields = ['patient__name', 'doctor__name']
    filterset_fields = ['patient', 'doctor', 'consult']
    ordering_fields = ['issue_date']
