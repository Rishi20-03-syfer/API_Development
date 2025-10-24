from rest_framework import serializers

class UserRegisterSerializer(serializers.Serializer):
    username=serializers.CharField(max_length=20)
    password=serializers.CharField(max_length=50)
    email=serializers.EmailField()