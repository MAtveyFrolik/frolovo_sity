from django.contrib import admin
from .models import (
    User, AppealCategory, Appeal, Attachment,
    AppealStatusLog, Notification, Message
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['email', 'full_name', 'role', 'is_active', 'date_joined']
    list_filter = ['role', 'is_active']
    search_fields = ['email', 'full_name']
    ordering = ['-date_joined']


@admin.register(AppealCategory)
class AppealCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']


class AttachmentInline(admin.TabularInline):
    model = Attachment
    extra = 0


class AppealStatusLogInline(admin.TabularInline):
    model = AppealStatusLog
    extra = 0
    readonly_fields = ['created_at']


@admin.register(Appeal)
class AppealAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'status', 'category', 'user', 'created_at']
    list_filter = ['status', 'category', 'created_at']
    search_fields = ['title', 'content', 'author_name']
    ordering = ['-created_at']
    inlines = [AttachmentInline, AppealStatusLogInline]


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'message', 'is_read', 'created_at']
    list_filter = ['is_read']


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['appeal', 'sender', 'content', 'created_at']
    list_filter = ['created_at']
