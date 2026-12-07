from django.contrib import admin

from .models import PrescriptionItem


@admin.register(PrescriptionItem)
class PrescriptionItemAdmin(admin.ModelAdmin):
    list_display = ['prescription', 'medication', 'dosage', 'frequency', 'duration']
    search_fields = ['medication__medication']
