from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import Prescription
from .serializers import PrescriptionSerializer

class PrescriptionViewSet(viewsets.ModelViewSet):
    # mais recentes primeiro; no mesmo dia, desempata pelo número (senão o Oracle devolve em qualquer ordem)
    queryset = Prescription.objects.select_related('patient', 'doctor').order_by('-issue_date', '-id')
    serializer_class = PrescriptionSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
