from django.test import TestCase
from django.urls import reverse
from .models import Complaint
from .services import analyze_complaint

class ComplaintFlowTests(TestCase):
    def test_lamp_complaint_is_analyzed_saved_and_shown(self):
        response = self.client.post(reverse("complaint_create"), {"description": "Біздің көшеде көше шамдары жанбайды", "address": ""})
        self.assertEqual(response.status_code, 302)
        complaint = Complaint.objects.get()
        self.assertEqual(complaint.category, "Көше жарығы")
        self.assertIn(complaint.priority, ["Төмен", "Орташа", "Жоғары"])
        detail = self.client.get(reverse("complaint_detail", args=[complaint.pk]))
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Көше жарығы")

    def test_empty_description_does_not_create_complaint(self):
        response = self.client.post(reverse("complaint_create"), {"description": "", "address": ""})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Complaint.objects.count(), 0)
        self.assertContains(response, "Өтініш мәтінін енгізіңіз")

    def test_home_list_about_and_detail(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        self.assertEqual(self.client.get(reverse("complaint_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("about")).status_code, 200)
        item = Complaint.objects.create(description="Жолда шұңқыр бар", category="Жолдар мен көлік", priority="Орташа", explanation="Талдау", responsible_department="Жол бағыты", recommendation="Нақтылаңыз")
        self.assertEqual(self.client.get(reverse("complaint_detail", args=[item.pk])).status_code, 200)

    def test_city_pulse_aggregates_and_similar_reports_by_neighborhood(self):
        common = {"description": "Көшеде шам жанбайды", "category": "Көше жарығы", "priority": "Орташа", "explanation": "Талдау", "responsible_department": "Жарық бағыты", "recommendation": "Хабарлау", "neighborhood": "Сол жағалау"}
        first = Complaint.objects.create(**common)
        Complaint.objects.create(**{**common, "description": "Шам әлі жанбайды"})
        detail = self.client.get(reverse("complaint_detail", args=[first.pk]))
        self.assertContains(detail, "ұқсас өтініштер")
        self.assertContains(detail, "#2")
        pulse = self.client.get(reverse("city_pulse"))
        self.assertEqual(pulse.status_code, 200)
        self.assertContains(pulse, "Сол жағалау")

    def test_city_pulse_handles_empty_data(self):
        response = self.client.get(reverse("city_pulse"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Аудан дерегі әзірге жоқ")

    def test_demo_rejects_empty_input(self):
        with self.assertRaises(ValueError):
            analyze_complaint("   ")
