from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [("reports", "0002_complaint_neighborhood")]

    operations = [
        migrations.CreateModel(
            name="SolutionProposal",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("body", models.TextField(max_length=1200, verbose_name="Шешім ұсынысы")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Ұсынылған уақыты")),
                ("complaint", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="solutions", to="reports.complaint", verbose_name="Өтініш")),
            ],
            options={"verbose_name": "Шешім ұсынысы", "verbose_name_plural": "Шешім ұсыныстары", "ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="SolutionVote",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("voter_session", models.CharField(max_length=40, verbose_name="Сеанс кілті")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Дауыс берілген уақыты")),
                ("proposal", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="votes", to="reports.solutionproposal", verbose_name="Ұсыныс")),
            ],
            options={"verbose_name": "Шешімге дауыс", "verbose_name_plural": "Шешімдерге дауыстар"},
        ),
        migrations.AddConstraint(
            model_name="solutionvote",
            constraint=models.UniqueConstraint(fields=("proposal", "voter_session"), name="one_vote_per_solution_session"),
        ),
    ]
