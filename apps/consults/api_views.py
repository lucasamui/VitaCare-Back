from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import Consult
from .serializers import ConsultSerializer

class ConsultViewSet(viewsets.ModelViewSet):
    queryset = Consult.objects.select_related('patient', 'doctor').prefetch_related('cid')
    serializer_class = ConsultSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
