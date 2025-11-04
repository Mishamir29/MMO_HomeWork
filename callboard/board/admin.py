from django.contrib import admin
from .models import Post, Response
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'content', 'author__username')
    date_hierarchy = 'created_at'

@admin.register(Response)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ('post', 'author', 'created_at', 'accepted')
    list_filter = ('accepted', 'created_at')
    search_fields = ('text', 'author__username', 'post__title')
