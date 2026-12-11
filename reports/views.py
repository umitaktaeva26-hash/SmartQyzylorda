from django.contrib import messages
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from django.shortcuts import get_object_or_404, redirect, render
from django.http import JsonResponse
from django.urls import reverse
from .forms import ComplaintForm, SolutionProposalForm, ComplaintCommentForm
from .models import Complaint, SolutionProposal, SolutionVote, ComplaintComment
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
    proposals = complaint.solutions.annotate(vote_count=Count("votes")).order_by("-vote_count", "created_at")
    session_key = request.session.session_key
    voted_ids = set(SolutionVote.objects.filter(proposal__complaint=complaint, voter_session=session_key).values_list("proposal_id", flat=True)) if session_key else set()
    return render(request, "reports/detail.html", {"complaint": complaint, "similar_complaints": similar, "proposals": proposals, "voted_ids": voted_ids, "solution_form": SolutionProposalForm(), "comments": complaint.comments.all(), "comment_form": ComplaintCommentForm()})

def add_complaint_comment(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    if request.method != "POST":
        return redirect("complaint_detail", pk=pk)
    form = ComplaintCommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.complaint = complaint
        comment.save()
        messages.success(request, "Пікіріңіз жарияланды.")
        return redirect(f"{reverse('complaint_detail', args=[pk])}#discussion")
    messages.error(request, "Пікір жарияланбады: " + " ".join(error for errors in form.errors.values() for error in errors))
    return redirect(f"{reverse('complaint_detail', args=[pk])}#discussion")

def add_solution(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    if request.method != "POST":
        return redirect("complaint_detail", pk=pk)
    form = SolutionProposalForm(request.POST)
    if form.is_valid():
        proposal = form.save(commit=False)
        proposal.complaint = complaint
        proposal.save()
        messages.success(request, "Ұсынысыңыз қосылды. Тұрғындар оған дауыс бере алады.")
        return redirect(f"{reverse('complaint_detail', args=[pk])}#solutions")
    messages.error(request, "Ұсыныс қосылмады: " + " ".join(error for errors in form.errors.values() for error in errors))
    return redirect("complaint_detail", pk=pk)

def vote_solution(request, pk, solution_id):
    if request.method != "POST":
        return redirect("complaint_detail", pk=pk)
    complaint = get_object_or_404(Complaint, pk=pk)
    proposal = get_object_or_404(SolutionProposal, pk=solution_id, complaint=complaint)
    if request.session.session_key is None:
        request.session.create()
    _, created = SolutionVote.objects.get_or_create(proposal=proposal, voter_session=request.session.session_key)
    if created:
        messages.success(request, "Дауыс қабылданды. Рақмет!")
    else:
        messages.info(request, "Бұл ұсынысқа осы браузерден дауыс берілген.")
    return redirect(f"{reverse('complaint_detail', args=[pk])}#solution-{solution_id}")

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
        "solution_total": SolutionProposal.objects.count(),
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
