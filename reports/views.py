from django.contrib import messages
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from django.shortcuts import get_object_or_404, redirect, render
from django.http import JsonResponse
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
    complaint = get_object_or_404(Complaint, pk=pk)
    similar = Complaint.objects.none()
    if complaint.neighborhood:
        similar = Complaint.objects.filter(category=complaint.category, neighborhood__iexact=complaint.neighborhood).exclude(pk=pk)[:5]
    return render(request, "reports/detail.html", {"complaint": complaint, "similar_complaints": similar})

def city_pulse(request):
    data = city_pulse_data()
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse(data)
    return render(request, "reports/impact.html", data)

def city_pulse_data():
    recent = Complaint.objects.filter(created_at__gte=timezone.now() - timedelta(days=30))
    return {
        "total": Complaint.objects.count(), "month_total": recent.count(),
        "open_total": Complaint.objects.exclude(status=Complaint.Status.RESOLVED).count(),
        "resolved_total": Complaint.objects.filter(status=Complaint.Status.RESOLVED).count(),
        "hot_spots": list(recent.exclude(neighborhood="").values("neighborhood", "category")
                           .annotate(total=Count("id")).order_by("-total", "neighborhood")[:8]),
        "categories": list(recent.values("category").annotate(total=Count("id")).order_by("-total")),
        "updated_at": timezone.localtime().isoformat(timespec="seconds"),
    }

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
