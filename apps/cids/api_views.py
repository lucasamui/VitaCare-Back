from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import Cid
from .serializers import CidSerializer

class CidViewSet(viewsets.ModelViewSet):
    queryset = Cid.objects.all()
    serializer_class = CidSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
