from django.conf import settings
from django.db import models


class Doctor(models.Model):

    SPECIALIZATION_CHOICES = [
        ('CARDIOLOGY', 'Cardiology'),
        ('DERMATOLOGY', 'Dermatology'),
        ('ENDOCRINOLOGY', 'Endocrinology'),
        ('GASTROENTEROLOGY', 'Gastroenterology'),
        ('GENERAL', 'General Medicine'),
        ('GYNECOLOGY', 'Gynecology & Obstetrics'),
        ('HEMATOLOGY', 'Hematology'),
        ('NEUROLOGY', 'Neurology'),
        ('ONCOLOGY', 'Oncology'),
        ('OPHTHALMOLOGY', 'Ophthalmology'),
        ('ORTHOPEDICS', 'Orthopedics'),
        ('PEDIATRICS', 'Pediatrics'),
        ('PSYCHIATRY', 'Psychiatry'),
        ('PULMONOLOGY', 'Pulmonology'),
        ('RADIOLOGY', 'Radiology'),
        ('SURGERY', 'Surgery'),
        ('UROLOGY', 'Urology'),
        ('OTHER', 'Other'),
    ]

    # Ownership
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='doctors',
        help_text='The user who created this doctor record.',
    )

    # Personal Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

    # Professional Information
    specialization = models.CharField(
        max_length=50, choices=SPECIALIZATION_CHOICES, default='GENERAL'
    )
    license_number = models.CharField(max_length=100, unique=True)
    years_of_experience = models.PositiveIntegerField(default=0)
    hospital_affiliation = models.CharField(max_length=255, blank=True, null=True)
    consultation_fee = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True
    )
    bio = models.TextField(blank=True, null=True)

    # Availability
    is_available = models.BooleanField(default=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'doctors'
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
        ordering = ['specialization', 'last_name']

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name} — {self.get_specialization_display()}"

    @property
    def full_name(self):
        return f"Dr. {self.first_name} {self.last_name}"
