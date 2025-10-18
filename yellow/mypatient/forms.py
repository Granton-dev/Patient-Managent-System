from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['first_name','last_name','date_of_birth','gender',
        'address','medical_history','phone']
        widgets = {
            'date_of_birth':forms.DateInput(attrs={'type':'date'}),
            'gender':forms.SelectL(choices=[('Male','Male'),('Female','Female'),('Other','Other')]),
            'address':forms.Textarea(attrs={'rows':3}),
            'medical_history':forms.Textarea(attrs={'rows':3}),
        }       