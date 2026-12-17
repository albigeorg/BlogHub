from django.contrib import admin
from .models import Blog

# Register your models here.

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'author',
        'category',
        'status',
        'created_at',
    )

    search_fields = (
        'title',
        'content',
    )

    list_filter = (
        'status',
        'category',
    )

    ordering = ('-created_at',)
