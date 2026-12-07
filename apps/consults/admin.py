from django.contrib import admin

from .models import Consult


@admin.register(Consult)
class ConsultAdmin(admin.ModelAdmin):
    list_display = ['id', 'patient', 'doctor', 'appointment_date', 'status']
    search_fields = ['patient__name', 'doctor__name']
    list_filter = ['status', 'doctor']
    filter_horizontal = ['cid']
