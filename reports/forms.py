from django import forms
from .models import Complaint

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ["description", "neighborhood", "address"]
        widgets = {"description": forms.Textarea(attrs={"rows": 6, "placeholder": "Мәселені қысқаша сипаттаңыз…"}), "neighborhood": forms.TextInput(attrs={"placeholder": "Мысалы: Сол жағалау (міндетті емес)"}), "address": forms.TextInput(attrs={"placeholder": "Көше немесе бағдар (міндетті емес)"})}
        error_messages = {"description": {"required": "Өтініш мәтінін енгізіңіз."}}

    def clean_description(self):
        value = self.cleaned_data["description"].strip()
        if not value:
            raise forms.ValidationError("Өтініш мәтіні бос болмауы керек.")
        return value
