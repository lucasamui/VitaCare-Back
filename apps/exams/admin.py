from django.contrib import admin

from .models import Exam


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['id', 'exam_type', 'consult', 'status', 'request_date']
    search_fields = ['exam_type']
    list_filter = ['status']
