from django.contrib import admin
from .models import Bookmark


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ['title', 'url', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'url']
    ordering = ['-created_at']
    readonly_fields = ['created_at']
