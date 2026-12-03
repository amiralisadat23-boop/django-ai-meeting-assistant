from django.conf import settings
from django.db import models

class Meeting(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="meetings")
    title = models.CharField(max_length=200)
    meeting_date = models.DateTimeField()
    participants = models.JSONField(default=list, blank=True)
    source_audio = models.FileField(upload_to="meeting-audio/%Y/%m/", blank=True, null=True)
    transcript = models.TextField(blank=True)
    summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title

class TranscriptSegment(models.Model):
    meeting = models.ForeignKey(Meeting, on_delete=models.CASCADE, related_name="segments")
    speaker = models.CharField(max_length=120, blank=True)
    start_seconds = models.FloatField(default=0)
    end_seconds = models.FloatField(default=0)
    text = models.TextField()
    class Meta:
        ordering = ["start_seconds"]

class ActionItem(models.Model):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        IN_PROGRESS = "in_progress", "In progress"
        DONE = "done", "Done"
    meeting = models.ForeignKey(Meeting, on_delete=models.CASCADE, related_name="action_items")
    title = models.CharField(max_length=240)
    assignee = models.CharField(max_length=160, blank=True)
    due_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.OPEN)
    created_at = models.DateTimeField(auto_now_add=True)
