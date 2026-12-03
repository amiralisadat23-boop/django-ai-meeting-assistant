from rest_framework import serializers
from .models import ActionItem, Meeting, TranscriptSegment

class TranscriptSegmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TranscriptSegment
        fields = ["id","meeting","speaker","start_seconds","end_seconds","text"]
        read_only_fields = ["id"]

class ActionItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActionItem
        fields = ["id","meeting","title","assignee","due_date","status","created_at"]
        read_only_fields = ["id","created_at"]

class MeetingSerializer(serializers.ModelSerializer):
    segments = TranscriptSegmentSerializer(many=True, read_only=True)
    action_items = ActionItemSerializer(many=True, read_only=True)
    class Meta:
        model = Meeting
        fields = ["id","title","meeting_date","participants","source_audio","transcript","summary","segments","action_items","created_at"]
        read_only_fields = ["id","summary","created_at"]
