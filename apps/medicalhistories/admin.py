from django.contrib import admin

from .models import MedicalHistory


@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'patient_name']
    search_fields = ['patient_name']
