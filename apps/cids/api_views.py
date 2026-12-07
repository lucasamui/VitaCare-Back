from rest_framework import viewsets

from .models import Cid
from .serializers import CidSerializer


class CidViewSet(viewsets.ModelViewSet):
    """Códigos CID-10 usados nos diagnósticos."""

    queryset = Cid.objects.all()
    serializer_class = CidSerializer
    search_fields = ['name']
    ordering_fields = ['name']
