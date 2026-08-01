from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError


class Appointment(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = "SCHEDULED", "Scheduled"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"

    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="patient_appointments",
    )
    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="doctor_appointments",
    )
    scheduled_start = models.DateTimeField()
    scheduled_end = models.DateTimeField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.SCHEDULED)
    reason = models.TextField(blank=True)

    def clean(self):
        if self.scheduled_start >= self.scheduled_end:
            raise ValidationError("Start time must be before end time.")

        overlapping = Appointment.objects.filter(
            doctor=self.doctor,
            scheduled_start__lt=self.scheduled_end,
            scheduled_end__gt=self.scheduled_start,
        ).exclude(pk=self.pk)

        if overlapping.exists():
            raise ValidationError("This doctor already has an appointment in that time window.")


    def __str__(self):
        return f"{self.patient} with {self.doctor} at {self.scheduled_start}"