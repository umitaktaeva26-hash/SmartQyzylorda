from django import forms
from .models import Complaint

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ["description", "address"]
        widgets = {"description": forms.Textarea(attrs={"rows": 6, "placeholder": "Мәселені қысқаша сипаттаңыз…"}), "address": forms.TextInput(attrs={"placeholder": "Аудан немесе мекенжай (міндетті емес)"})}
        error_messages = {"description": {"required": "Өтініш мәтінін енгізіңіз."}}

    def clean_description(self):
        value = self.cleaned_data["description"].strip()
        if not value:
            raise forms.ValidationError("Өтініш мәтіні бос болмауы керек.")
        return value
