from rest_framework import serializers
from .models import Patient
class PatientSerializer(serializers.ModelSerializer):
    fname = serializers.CharField(max_length=100,help_text="jhon")
    lname = serializers.CharField(max_length=100,help_text="doe")
    blood_group = serializers.CharField(max_length=3,help_text="O+")
    class Meta:
        model = Patient
        fields = ['id','fname','lname','age','blood_group']