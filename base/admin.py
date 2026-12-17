from django.contrib import admin
from .models import Todolist


 # Register your models here.
class TodolistAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'created_at', 'updated_at', 'is_completed', 'time')
    list_filter = ('is_completed', 'created_at', 'updated_at')
    search_fields = ('title', 'description')
    list_per_page = 5
    list_editable = ('is_completed',)
admin.site.register(Todolist, TodolistAdmin )