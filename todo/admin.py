from django.contrib import admin

from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "is_completed", "start_date", "end_date", "created_at")
    list_filter = ("is_completed", "start_date", "end_date")
    search_fields = ("title", "description")
