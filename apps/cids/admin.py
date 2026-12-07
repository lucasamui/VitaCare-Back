from django.contrib import admin

from .models import Cid


@admin.register(Cid)
class CidAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name', 'description']
