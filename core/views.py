from django.shortcuts import render
from rest_framework.decorators import api_view
from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema,OpenApiExample
from . import serializers
# Create your views here.

@extend_schema(
    request=serializers.UserRegisterSerializer,
    examples=[
        OpenApiExample(
            name="Register a user",
            summary="example json to register a user",
            value={
                "username":"rishi",
                "email":"example@gmail.com",
                "password":"password"
            }
        )
    ]
)
@api_view(["POST"])
def register_user(request):
    username=request.data.get("username")
    password=request.data.get("password")
    email=request.data.get("email")
    if not username or not password:
        return Response({"errormsg":"Provide valid email or password"},status=status.HTTP_400_BAD_REQUEST)
    elif User.objects.filter(username=username).exists():
        return Response({"error":"user already exists."},status=status.HTTP_400_BAD_REQUEST)
    User(username=username,email=email,password=password).save()
    return Response({"success":"User created successfully."},status=status.HTTP_200_OK)

    