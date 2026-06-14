from django.db import models
from django.conf import settings


class Role(models.TextChoices): # This has two values fist one is what gets saved in database and second one is what gets displayed in admin panel (human readable)
    OWNER = "OWNER", "Owner"
    ADMIN = "ADMIN", "Admin"
    MEMBER = "MEMBER", "Member"
    VIEWER = "VIEWER", "Viewer"


class Organization(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT, # Means if the owner is deleted, the organization will not be deleted, but the owner field will be set to null. This allows us to keep the organization data even if the owner is no longer available.
        related_name="owned_organizations"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class OrganizationMember(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE, # Means if the user is deleted, their memberships will also be deleted
        related_name="organization_memberships"
    )
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="members"
    )
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.MEMBER
    )
    joining_date = models.DateTimeField(auto_now_add=True)

    class Meta: # For extra rules on the model
        unique_together = ("user", "organization") # This means that a user can only have one membership per organization. It prevents duplicate memberships for the same user and organization.

    def __str__(self):
        return f"{self.user.email} - {self.organization.name} - {self.role}"