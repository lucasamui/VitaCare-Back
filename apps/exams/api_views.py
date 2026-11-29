from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import Exam
from .serializers import ExamSerializer

class ExamViewSet(viewsets.ModelViewSet):
    # mais recentes primeiro; no mesmo dia, desempata pelo número (senão o Oracle devolve em qualquer ordem)
    queryset = Exam.objects.order_by('-request_date', '-id')
    serializer_class = ExamSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
