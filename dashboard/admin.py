from django.contrib import admin
from .models import UserProfile, DashboardStats, ChartData, TableData

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'user__email', 'phone']

@admin.register(DashboardStats)
class DashboardStatsAdmin(admin.ModelAdmin):
    list_display = ['title', 'value', 'icon', 'color', 'created_at']
    list_filter = ['color', 'created_at']
    search_fields = ['title']

@admin.register(ChartData)
class ChartDataAdmin(admin.ModelAdmin):
    list_display = ['chart_type', 'label', 'created_at']
    list_filter = ['chart_type', 'created_at']
    search_fields = ['label']

@admin.register(TableData)
class TableDataAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'office', 'age', 'start_date', 'salary']
    list_filter = ['office', 'position', 'start_date']
    search_fields = ['name', 'position', 'office']
    date_hierarchy = 'start_date'
