from rest_framework.routers import DefaultRouter
from .views import ActionItemViewSet, MeetingViewSet, TranscriptSegmentViewSet
router = DefaultRouter()
router.register("meetings", MeetingViewSet, basename="meeting")
router.register("segments", TranscriptSegmentViewSet, basename="segment")
router.register("action-items", ActionItemViewSet, basename="action-item")
urlpatterns = router.urls
