from django.db import models

# Create your models here
from django.contrib.auth.models import AbstractUser


#  TENANT MODEL

class Tenant(models.Model):

    PLAN_CHOICES = [
        ("free", "Free"),
        ("pro", "Pro"),
        ("enterprise", "Enterprise"),
    ]

    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)

    is_active = models.BooleanField(default=True)
    plan = models.CharField(max_length=20, choices=PLAN_CHOICES, default="free")

    max_users = models.IntegerField(default=3)  # free=3, pro=10, enterprise=9999

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

#  TENANT USER (CUSTOM USER)

class TenantUser(AbstractUser):

    ROLE_CHOICES = [
        ("owner", "Owner"),
        ("admin", "Admin"),
        ("sales_rep", "Sales Rep"),
    ]

    tenant = models.ForeignKey(
        Tenant,
        on_delete=models.CASCADE,
        related_name="users"
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="sales_rep")

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.username} ({self.role})"



#  LEAD (BUYER / CUSTOMER)

class Lead(models.Model):

    STATUS_CHOICES = [
        ("new", "New"),
        ("contacted", "Contacted"),
        ("qualified", "Qualified"),
        ("lost", "Lost"),
    ]

    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name="leads")

    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")

    assigned_to = models.ForeignKey(
        TenantUser,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_leads"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name



#  DEAL

class Deal(models.Model):

    STAGE_CHOICES = [
        ("prospect", "Prospect"),
        ("negotiation", "Negotiation"),
        ("won", "Won"),
        ("lost", "Lost"),
    ]

    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name="deals")

    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="deals")

    title = models.CharField(max_length=255)
    value = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    stage = models.CharField(max_length=20, choices=STAGE_CHOICES, default="prospect")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

#  AUDIT LOG (SYSTEM TRACKING)

class AuditLog(models.Model):

    ACTION_CHOICES = [
        ("create", "Create"),
        ("update", "Update"),
        ("delete", "Delete"),
        ("login", "Login"),
        ("assign", "Assign"),
    ]

    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name="audit_logs")

    user = models.ForeignKey(TenantUser, on_delete=models.SET_NULL, null=True)

    action = models.CharField(max_length=20, choices=ACTION_CHOICES)

    model_name = models.CharField(max_length=100)
    object_id = models.IntegerField(null=True, blank=True)

    description = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.action} - {self.model_name}"