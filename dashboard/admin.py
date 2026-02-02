from django.contrib import admin
from .models import SearchHistory


@admin.register(SearchHistory)
class SearchHistoryAdmin(admin.ModelAdmin):
    list_display = ['location', 'timestamp']
    list_filter = ['timestamp']
    search_fields = ['location']
    readonly_fields = ['timestamp']
    ordering = ['-timestamp']
