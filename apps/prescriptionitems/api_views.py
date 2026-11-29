from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import PrescriptionItem
from .serializers import PrescriptionItemSerializer

class PrescriptionItemViewSet(viewsets.ModelViewSet):
    # itens na ordem em que foram cadastrados
    queryset = PrescriptionItem.objects.order_by('id')
    serializer_class = PrescriptionItemSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
