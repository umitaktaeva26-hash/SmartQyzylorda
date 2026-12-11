from django import forms
from .models import Complaint, SolutionProposal, ComplaintComment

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


class SolutionProposalForm(forms.ModelForm):
    class Meta:
        model = SolutionProposal
        fields = ["body"]
        widgets = {"body": forms.Textarea(attrs={"id": "id_solution_body", "rows": 4, "placeholder": "Мәселені шешуге болатын нақты ұсыныс жазыңыз…", "maxlength": 1200})}
        error_messages = {"body": {"required": "Шешіміңізді жазыңыз."}}

    def clean_body(self):
        value = self.cleaned_data["body"].strip()
        if len(value) < 15:
            raise forms.ValidationError("Ұсыныс кемінде 15 таңбадан тұрсын.")
        return value


class ComplaintCommentForm(forms.ModelForm):
    class Meta:
        model = ComplaintComment
        fields = ["body"]
        widgets = {"body": forms.Textarea(attrs={"id": "id_comment_body", "rows": 3, "placeholder": "Қосымша ақпарат немесе пікір қалдырыңыз…", "maxlength": 1200})}

    def clean_body(self):
        value = self.cleaned_data["body"].strip()
        if len(value) < 3:
            raise forms.ValidationError("Пікір кемінде 3 таңбадан тұрсын.")
        return value
