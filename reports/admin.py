from django.contrib import admin
from .models import Complaint, SolutionProposal, SolutionVote, ComplaintComment

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("id", "category", "priority", "status", "created_at")
    list_filter = ("category", "priority", "status", "created_at")
    search_fields = ("description", "address", "neighborhood")

@admin.register(SolutionProposal)
class SolutionProposalAdmin(admin.ModelAdmin):
    list_display = ("id", "complaint", "created_at")
    search_fields = ("body", "complaint__description")

@admin.register(SolutionVote)
class SolutionVoteAdmin(admin.ModelAdmin):
    list_display = ("id", "proposal", "created_at")

@admin.register(ComplaintComment)
class ComplaintCommentAdmin(admin.ModelAdmin):
    list_display = ("id", "complaint", "created_at")
    search_fields = ("body", "complaint__description")
