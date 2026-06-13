from django.contrib import admin

from django.contrib import admin
from .models import Inquiry

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'destination', 'travelers', 'budget', 'submitted_at')
    search_fields = ('name', 'email', 'destination')
    list_filter = ('destination', 'budget', 'submitted_at')
    ordering = ('-submitted_at',)
