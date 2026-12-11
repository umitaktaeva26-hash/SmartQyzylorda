from django.db import models

class Complaint(models.Model):
    class Priority(models.TextChoices):
        LOW = "Төмен", "Төмен"
        MEDIUM = "Орташа", "Орташа"
        HIGH = "Жоғары", "Жоғары"

    class Status(models.TextChoices):
        NEW = "Жаңа", "Жаңа"
        REVIEWING = "Қаралуда", "Қаралуда"
        RESOLVED = "Шешілді", "Шешілді"

    description = models.TextField("Өтініш мәтіні", max_length=2000)
    address = models.CharField("Мекенжай / аудан", max_length=250, blank=True)
    neighborhood = models.CharField("Аудан / шағынаудан", max_length=120, blank=True, db_index=True)
    category = models.CharField("Санат", max_length=80)
    priority = models.CharField("Басымдық", max_length=20, choices=Priority.choices)
    explanation = models.TextField("Талдау түсіндірмесі")
    responsible_department = models.CharField("Жауапты бағыт", max_length=180)
    recommendation = models.TextField("Ұсыныс")
    created_at = models.DateTimeField("Құрылған күні", auto_now_add=True)
    status = models.CharField("Мәртебе", max_length=20, choices=Status.choices, default=Status.NEW)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Өтініш"
        verbose_name_plural = "Өтініштер"

    def __str__(self):
        return f"#{self.pk} — {self.category}"
