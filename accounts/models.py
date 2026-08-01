from django.db import models


from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    class Role(models.TextChoices):
        PATIENT = 'patient', 'patient'
        DOCTOR = 'doctor', 'doctor'
        NURSE = 'nurse', 'nurse'
        ADMIN = 'admin', 'admin'

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.PATIENT)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_verified = models.BooleanField(default=False)