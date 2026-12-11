from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [("reports", "0003_solutionproposal_solutionvote")]

    operations = [
        migrations.CreateModel(
            name="ComplaintComment",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("body", models.TextField(max_length=1200, verbose_name="Түсініктеме")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Жарияланған уақыты")),
                ("complaint", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="comments", to="reports.complaint", verbose_name="Өтініш")),
            ],
            options={"verbose_name": "Тұрғын пікірі", "verbose_name_plural": "Тұрғын пікірлері", "ordering": ["-created_at"]},
        ),
    ]
