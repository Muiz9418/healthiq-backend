from rest_framework import serializers

from .models import PatientProfile


class PatientProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientProfile
        fields = ["id", "user", "mrn", "date_of_birth", "address",
                  "emergency_contact_name", "emergency_contact_phone"]
        read_only_fields = ["mrn"]