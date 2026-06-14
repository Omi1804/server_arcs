from django.contrib import admin
from .models import Organization, OrganizationMember

# Register your models here.
@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "owner", "created_at")
    search_fields = ("name", "slug", "owner__email")
    list_filter = ("created_at",)


@admin.register(OrganizationMember)
class OrganizationMemberAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "organization", "role", "joining_date")
    search_fields = ("user__email", "organization__name")
    list_filter = ("role", "joining_date")