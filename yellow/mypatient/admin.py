from django.contrib import admin
from .models import Patient

# Register your models here.
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "date_of_birth",
        "gender",
        "address",
        "medical_history",
        "phone",
        "date_registered",
    )
    list_filter = ("gender", "date_registered")
    search_fields = ("firstname", "last_name")



