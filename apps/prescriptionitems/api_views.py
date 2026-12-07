from rest_framework import viewsets

from .models import PrescriptionItem
from .serializers import PrescriptionItemSerializer


class PrescriptionItemViewSet(viewsets.ModelViewSet):
    """Medicamentos de cada receita (dosagem, frequência e duração)."""

    # itens na ordem em que foram cadastrados
    queryset = PrescriptionItem.objects.order_by('id')
    serializer_class = PrescriptionItemSerializer
    search_fields = ['medication__medication', 'dosage']
    filterset_fields = ['prescription', 'medication']
    ordering_fields = ['id']
