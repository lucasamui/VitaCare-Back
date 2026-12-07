from rest_framework import viewsets

from .models import Consult
from .serializers import ConsultSerializer


class ConsultViewSet(viewsets.ModelViewSet):
    """Consultas, com um ou mais diagnósticos (CID-10)."""

    queryset = Consult.objects.select_related('patient', 'doctor').prefetch_related('cid')
    serializer_class = ConsultSerializer
    search_fields = ['patient__name', 'doctor__name']
    filterset_fields = ['status', 'patient', 'doctor']
    ordering_fields = ['appointment_date']
