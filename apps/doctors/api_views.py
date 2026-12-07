from rest_framework import viewsets

from .models import Doctor
from .serializers import DoctorSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    """Médicos da clínica (CRM único)."""

    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    search_fields = ['name', 'crm', 'specialty']
    filterset_fields = ['specialty']
    ordering_fields = ['name', 'specialty']
