from django.db import models
from django.conf import settings
from projects.models import Project
from organizations.models import Organization

class Action(models.TextChoices):
    USER_CREATED = "USER_CREATED", "User Created"
    USER_UPDATED = "USER_UPDATED", "User Updated"
    USER_DELETED = "USER_DELETED", "User Deleted"

    ORGANIZATION_CREATED = "ORGANIZATION_CREATED", "Organization Created"
    ORGANIZATION_UPDATED = "ORGANIZATION_UPDATED", "Organization Updated"
    ORGANIZATION_DELETED = "ORGANIZATION_DELETED", "Organization Deleted"

    MEMBER_ADDED = "MEMBER_ADDED", "Member Added"
    MEMBER_UPDATED = "MEMBER_UPDATED", "Member Updated"
    MEMBER_REMOVED = "MEMBER_REMOVED", "Member Removed"

    PROJECT_CREATED = "PROJECT_CREATED", "Project Created"
    PROJECT_UPDATED = "PROJECT_UPDATED", "Project Updated"
    PROJECT_DELETED = "PROJECT_DELETED", "Project Deleted"


class AuditLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs"
    )
    project = models.ForeignKey(
        Project,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs"
    )
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="audit_logs"
    )
    action = models.CharField(max_length=50, choices=Action.choices)
    entity_type = models.CharField(max_length=100)
    entity_id = models.CharField(max_length=255)
    metadata = models.JSONField(null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.action} - {self.entity_type} - {self.entity_id}"

