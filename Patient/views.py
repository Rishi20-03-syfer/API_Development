from urllib import request
from psycopg2.extensions import Int
from .models import Patient
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from . import serializers
from rest_framework import status
from drf_spectacular.utils import extend_schema,OpenApiExample,OpenApiParameter
# Create your views here.

# This is a API for fetching patient data

# Get
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_patient_data(request):
    patient = Patient.objects.all()
    serializer = serializers.PatientSerializer(patient,many=True)
    return Response(serializer.data)

# Post
@extend_schema(
    request = serializers.PatientSerializer,
    responses = serializers.PatientSerializer,
    description = "API to add patient",
    examples=[
        OpenApiExample(
            name="Patient Post request",
            summary="Sample data for creating new patient entry",
            value={
                "fname":"rishi",
                "lname":"vyas",
                "age":22,
                "blood_group":"O+"
            }
        )
    ]
)
@api_view(["POST"])
def post_patient_data(request):
    serializer = serializers.PatientSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)

# Put
@extend_schema(
    request=serializers.PatientSerializer,
    responses=serializers.PatientSerializer,
    description="Update a specific patient entry",
    parameters=[
        OpenApiParameter(
            name='id',
            type=int,
            location=OpenApiParameter.QUERY
        )
    ],
    examples=[
        OpenApiExample(
            name="Update patient data by id",
            value=
                {
                "fname":"rishi",
                "lname":"vyas",
                "age":22,
                "blood_group":"O+"
            }
        )
    ]
)
@api_view(["PUT"])
def update_patient_data(request):
    id = request.query_params.get('id')
    patient = Patient.objects.get(id=id)
    serializer = serializers.PatientSerializer(patient,data=request.data)
    try:
        if serializer.is_valid():
            serializer.save()
            return Response({"success":f"Patient data with id {id}"},status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error":str(e)},status=status.HTTP_400_BAD_REQUEST)
    

# Delete
@extend_schema(
    description="Api to delete patient record",
    parameters=[
        OpenApiParameter(
            name="id",
            type=int,
            location=OpenApiParameter.QUERY
        )
    ]
)
@api_view(["DELETE"])
def delete_patient_data(request):
    id = request.query_params.get("id")
    try:
        Patient.objects.get(id=id).delete()     
        return Response({"success":f"Patient with id {id} deleted successfully"},status=status.HTTP_200_OK)
    except Patient.DoesNotExists:
        return Response({"error":f"Patient with id {id} does not exists"},status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def get_data(request):
    return Response({"data":"Some data"})