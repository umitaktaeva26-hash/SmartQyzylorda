from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("reports", "0001_initial")]

    operations = [
        migrations.AddField(
            model_name="complaint",
            name="neighborhood",
            field=models.CharField(blank=True, db_index=True, max_length=120, verbose_name="Аудан / шағынаудан"),
        ),
    ]
