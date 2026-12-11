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


class SolutionProposal(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name="solutions", verbose_name="Өтініш")
    body = models.TextField("Шешім ұсынысы", max_length=1200)
    created_at = models.DateTimeField("Ұсынылған уақыты", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Шешім ұсынысы"
        verbose_name_plural = "Шешім ұсыныстары"

    def __str__(self):
        return f"Өтініш #{self.complaint_id} шешімі"


class SolutionVote(models.Model):
    proposal = models.ForeignKey(SolutionProposal, on_delete=models.CASCADE, related_name="votes", verbose_name="Ұсыныс")
    voter_session = models.CharField("Сеанс кілті", max_length=40)
    created_at = models.DateTimeField("Дауыс берілген уақыты", auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["proposal", "voter_session"], name="one_vote_per_solution_session")]
        verbose_name = "Шешімге дауыс"
        verbose_name_plural = "Шешімдерге дауыстар"


class ComplaintComment(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name="comments", verbose_name="Өтініш")
    body = models.TextField("Түсініктеме", max_length=1200)
    created_at = models.DateTimeField("Жарияланған уақыты", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Тұрғын пікірі"
        verbose_name_plural = "Тұрғын пікірлері"

    def __str__(self):
        return f"Өтініш #{self.complaint_id} пікірі"
