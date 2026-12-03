from django.contrib import admin
from .models import ActionItem, Meeting, TranscriptSegment
admin.site.register(Meeting)
admin.site.register(TranscriptSegment)
admin.site.register(ActionItem)
