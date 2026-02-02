from django.contrib import admin
from .models import Guest

@admin.register(Guest)
class GuestAdmin(admin.ModelAdmin):
    list_display = ('name', 'spouse', 'attendance', 'created_at')
    list_filter = ('attendance',)
    search_fields = ('name',)