from django.contrib import admin

from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'cpf', 'health_insurance', 'emergency_contact']
    search_fields = ['name', 'cpf', 'email']
    list_filter = ['sex', 'health_insurance']
