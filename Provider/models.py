from django.db import models
from core.models import BaseModel
from core.constants import GENDER_CHOICES,PROVIDER_ROLES
from django.core.validators import RegexValidator
# Create your models here.

class Provider(BaseModel):
    first_name = models.CharField(max_length=255, default="First Name")
    middle_name = models.CharField(max_length=255, blank=True, null=True)
    last_name = models.CharField(max_length=255, default="Last Name")
    display_name = models.CharField(max_length=255, null=True, blank=True)
    gender = models.CharField(
        max_length=20, choices=GENDER_CHOICES, default="Male"
    )
    email = models.EmailField(
        unique=True,
        error_messages={"unique": "Provider with this email already exists."},
    )
    phone = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                regex=r"^(\([0-9]{3}\) |[0-9]{3}-)[0-9]{3}-[0-9]{4}$",
                message="Phone number format must be one of (XXX) XXX-XXXX or XXX-XXX-XXXX",
                code="invalid_phone",
            )
        ],
        blank=True,
    )
    role = models.CharField(
        max_length=30, choices=PROVIDER_ROLES, null=True, blank=True
    )