from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom user model
class CustomUser(AbstractUser):
    USER_TYPES = [
        ('admin', 'Admin'),
        ('employ', 'Employ'),
    ]
    user_type = models.CharField(max_length=10, choices=USER_TYPES, null=True)

# Company model
class CompanyModel(models.Model):
    company_name = models.CharField(max_length=100)
    location = models.TextField(null=True, blank=True)
    contact = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.company_name

