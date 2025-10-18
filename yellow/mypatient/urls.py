from django.urls import path
from . import views

urlpatterns = [
    path("", views.patient, name="patient"),
    path("delete/<int:patient_id>/", views.delete_patient, name="delete_patient"),
    path("edit/<int:patient_id>/", views.edit_patient, name="edit_patient"),
]