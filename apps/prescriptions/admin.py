from django.contrib import admin

from prescriptionitems.models import PrescriptionItem

from .models import Prescription


class PrescriptionItemInline(admin.TabularInline):
    model = PrescriptionItem
    extra = 1


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['id', 'patient', 'doctor', 'issue_date']
    search_fields = ['patient__name', 'doctor__name']
    inlines = [PrescriptionItemInline]
