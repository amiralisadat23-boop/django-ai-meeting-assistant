from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Meeting", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=200)), ("meeting_date", models.DateTimeField()),
            ("participants", models.JSONField(blank=True, default=list)),
            ("source_audio", models.FileField(blank=True, null=True, upload_to="meeting-audio/%Y/%m/")),
            ("transcript", models.TextField(blank=True)), ("summary", models.TextField(blank=True)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("owner", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="meetings", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name="ActionItem", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=240)), ("assignee", models.CharField(blank=True, max_length=160)),
            ("due_date", models.DateField(blank=True, null=True)),
            ("status", models.CharField(choices=[("open","Open"),("in_progress","In progress"),("done","Done")], default="open", max_length=20)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("meeting", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="action_items", to="meetings.meeting")),
        ]),
        migrations.CreateModel(name="TranscriptSegment", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("speaker", models.CharField(blank=True, max_length=120)), ("start_seconds", models.FloatField(default=0)),
            ("end_seconds", models.FloatField(default=0)), ("text", models.TextField()),
            ("meeting", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="segments", to="meetings.meeting")),
        ], options={"ordering":["start_seconds"]}),
    ]
