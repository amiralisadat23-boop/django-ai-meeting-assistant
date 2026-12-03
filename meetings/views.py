from rest_framework import permissions, serializers, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import ActionItem, Meeting, TranscriptSegment
from .serializers import ActionItemSerializer, MeetingSerializer, TranscriptSegmentSerializer
from .services import summarize_transcript

class MeetingViewSet(viewsets.ModelViewSet):
    serializer_class = MeetingSerializer
    permission_classes = [permissions.IsAuthenticated]
    search_fields = ["title", "transcript"]
    ordering_fields = ["meeting_date", "created_at"]
    def get_queryset(self):
        return Meeting.objects.filter(owner=self.request.user).order_by("-meeting_date")
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    @action(detail=True, methods=["post"])
    def summarize(self, request, pk=None):
        meeting = self.get_object()
        meeting.summary = summarize_transcript(meeting.transcript)
        meeting.save(update_fields=["summary"])
        return Response({"summary": meeting.summary})

class OwnedMeetingChildViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return self.queryset.filter(meeting__owner=self.request.user)
    def perform_create(self, serializer):
        meeting = serializer.validated_data["meeting"]
        if meeting.owner_id != self.request.user.id:
            raise serializers.ValidationError({"meeting":"You can only add data to your own meetings."})
        serializer.save()

class TranscriptSegmentViewSet(OwnedMeetingChildViewSet):
    queryset = TranscriptSegment.objects.select_related("meeting").all()
    serializer_class = TranscriptSegmentSerializer

class ActionItemViewSet(OwnedMeetingChildViewSet):
    queryset = ActionItem.objects.select_related("meeting").all()
    serializer_class = ActionItemSerializer
    filterset_fields = ["status", "assignee"]
