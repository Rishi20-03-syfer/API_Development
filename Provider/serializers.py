from .models import Provider
from rest_framework.serializers import ModelSerializer

class ProviderSerializer(ModelSerializer):
    class Meta:
        model = Provider
        fields = ["first_name","last_name","middle_name","gender","email","phone","role"]