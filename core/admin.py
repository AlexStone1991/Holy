# core/admin.py
from django.contrib import admin
from .models import Reviews, Song, VideoVK


@admin.register(Reviews)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["id", "client_name", "text", "rating", "status", "created_at"]
    list_filter = ["status", "rating"]
    actions = ["publish_reviews"]

    def publish_reviews(self, request, queryset):
        queryset.update(status="published")
    publish_reviews.short_description = "Опубликовать выбранные отзывы"

@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ["title", "artist", "genre", "is_active"]
    list_filter = ["genre", "is_active"]
    search_fields = ["title", "artist"]
    list_editable = ["is_active"]

@admin.register(VideoVK)
class VideoVKAdmin(admin.ModelAdmin):
    list_display = ["title", "vk_url", "is_active", "order"]
    list_filter = ["title", "is_active"]
    list_editable = ["is_active", "order"]
