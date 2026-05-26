from django.db import models
from django.contrib.auth.models import AbstractUser

# 1. The Master Tenant Table (Managed by Super Admin)
class Clinic(models.Model):
    BUSINESS_CHOICES = (
        ('clinic', 'Clinic / Hospital'),
        ('groomer', 'Grooming Salon'),
        ('boarding', 'Boarding / Daycare'),
        ('lab', 'Diagnostic Laboratory'),
        ('store', 'Pet Store / Retail'),
    )
    
    name = models.CharField(max_length=255)
    business_type = models.CharField(max_length=20, choices=BUSINESS_CHOICES, default='clinic')
    code = models.CharField(max_length=50, unique=True) # e.g., 'PAWSKOLKATA'
    email = models.EmailField(unique=True)
    contact_number = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.get_business_type_display()})"

# 2. The Custom User Model with System Roles
class User(AbstractUser):
    ROLE_CHOICES = (
        ('super_admin', 'Super Admin'),
        ('clinic_admin', 'Clinic Admin'),
        ('doctor', 'Doctor'),
        ('staff', 'Staff'),
        ('client', 'Client'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='client')
    # Every user links back to their specific business tenancy
    clinic = models.ForeignKey(Clinic, on_delete=models.CASCADE, null=True, blank=True, related_name='users')

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"