from django.urls import path
from . import views

urlpatterns = [path("", views.home, name="home"), path("impact/", views.city_pulse, name="city_pulse"), path("complaint/create/", views.create_complaint, name="complaint_create"), path("complaint/<int:pk>/", views.complaint_detail, name="complaint_detail"), path("complaints/", views.complaint_list, name="complaint_list"), path("about/", views.about, name="about")]
