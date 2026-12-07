from rest_framework import viewsets

from .models import Exam
from .serializers import ExamSerializer


class ExamViewSet(viewsets.ModelViewSet):
    """Exames solicitados nas consultas."""

    # mais recentes primeiro; no mesmo dia, desempata pelo número (senão o Oracle devolve em qualquer ordem)
    queryset = Exam.objects.order_by('-request_date', '-id')
    serializer_class = ExamSerializer
    search_fields = ['exam_type']
    filterset_fields = ['status', 'consult']
    ordering_fields = ['request_date', 'exam_type']
