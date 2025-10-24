from django.urls import path
from . import views
urlpatterns = [
    path("",views.get_patient_data,name="GET"),
    path("create/",views.post_patient_data,name="POST"),
    path("update/",views.update_patient_data,name="Update"),
    path("delete/",views.delete_patient_data,name="DELETE")
]