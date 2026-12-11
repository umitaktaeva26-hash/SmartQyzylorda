from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ComplaintForm
from .models import Complaint
from .services import analyze_complaint

def home(request):
    return render(request, "reports/home.html", {"count": Complaint.objects.count(), "categories": ["Жолдар мен көлік", "Қоқыс пен тазалық", "Көше жарығы", "Су және кәріз", "Қоғамдық қауіпсіздік", "Басқа мәселе"]})

def create_complaint(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            try:
                result = analyze_complaint(complaint.description)
            except (ValueError, TypeError) as error:
                form.add_error("description", str(error))
            else:
                for key, value in result.items():
                    setattr(complaint, key, value)
                complaint.save()
                messages.success(request, "Өтінішіңіз сақталды және AI DEMO арқылы талданды.")
                return redirect("complaint_detail", pk=complaint.pk)
    else:
        form = ComplaintForm()
    return render(request, "reports/create.html", {"form": form})

def complaint_detail(request, pk):
    return render(request, "reports/detail.html", {"complaint": get_object_or_404(Complaint, pk=pk)})

def complaint_list(request):
    complaints = Complaint.objects.all()
    category = request.GET.get("category", "")
    priority = request.GET.get("priority", "")
    if category:
        complaints = complaints.filter(category=category)
    if priority:
        complaints = complaints.filter(priority=priority)
    return render(request, "reports/list.html", {"complaints": complaints, "categories": ["Жолдар мен көлік", "Қоқыс пен тазалық", "Көше жарығы", "Су және кәріз", "Қоғамдық қауіпсіздік", "Басқа мәселе"], "priorities": Complaint.Priority.choices, "selected_category": category, "selected_priority": priority})

def about(request):
    return render(request, "reports/about.html")
