from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Patient
import json

def patient(request):
    if request.method == "POST":
        # Check if this is an edit operation
        patient_id = request.POST.get("patient_id")
        
        if patient_id:
            # Edit existing patient
            return edit_patient(request, patient_id)
        else:
            # Add new patient
            return add_patient(request)
    
    patients = Patient.objects.all().order_by('-date_registered')
    return render(request, "patient.html", {"patients": patients})

def add_patient(request):
    """Handle adding new patients"""
    first_name = request.POST.get("firstName")
    last_name = request.POST.get("lastName")
    date_of_birth = request.POST.get("dateofBirth")
    gender = request.POST.get("gender")
    address = request.POST.get("address")
    medical_history = request.POST.get("medicalHistory")
    
    # Validate required fields
    if not all([first_name, last_name, date_of_birth, gender]):
        patients = Patient.objects.all()
        return render(request, "patient.html", {
            "patients": patients,
            "error": "Please fill all required fields"
        })
    
    try:
        # Create patient
        Patient.objects.create(
            first_name=first_name,
            last_name=last_name,
            date_of_birth=date_of_birth,
            gender=gender,
            address=address,
            medical_history=medical_history,
        )
        return redirect("patient")
    except Exception as e:
        patients = Patient.objects.all()
        return render(request, "patient.html", {
            "patients": patients,
            "error": f"Error creating patient: {str(e)}"
        })

def delete_patient(request, patient_id):
    """Handle deleting patients"""
    if request.method == "POST":
        try:
            patient = get_object_or_404(Patient, id=patient_id)
            patient.delete()
            return redirect("patient")
        except Exception as e:
            patients = Patient.objects.all()
            return render(request, "patient.html", {
                "patients": patients,
                "error": f"Error deleting patient: {str(e)}"
            })
    return redirect("patient")

def edit_patient(request, patient_id=None):
    """Handle editing patients - can be called directly or via patient view"""
    if request.method == "POST" and not patient_id:
        # Called from the main patient view with patient_id in POST data
        patient_id = request.POST.get("patient_id")
    
    patient_obj = get_object_or_404(Patient, id=patient_id)
    
    if request.method == "POST":
        # Update patient data
        patient_obj.first_name = request.POST.get("firstName")
        patient_obj.last_name = request.POST.get("lastName")
        patient_obj.date_of_birth = request.POST.get("dateofBirth")
        patient_obj.gender = request.POST.get("gender")
        patient_obj.address = request.POST.get("address")
        patient_obj.medical_history = request.POST.get("medicalHistory")
        
        try:
            patient_obj.save()
            return redirect("patient")
        except Exception as e:
            patients = Patient.objects.all()
            return render(request, "patient.html", {
                "patients": patients,
                "error": f"Error updating patient: {str(e)}"
            })
    
    # GET request - show form with patient data
    patients = Patient.objects.all().order_by('-date_registered')
    return render(request, "patient.html", {
        "patients": patients,
        "editing_patient": patient_obj
    })