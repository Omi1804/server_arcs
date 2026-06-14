from django.contrib import admin
from .models import AuditLog

# Register your models here.
@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("id", "action", "entity_type", "entity_id", "user", "organization", "created_at")
    search_fields = ("action", "entity_type", "entity_id", "user__email", "organization__name")
    list_filter = ("action", "created_at")
    readonly_fields = ("created_at",)