from rest_framework.routers import DefaultRouter

from .views import TimetableEntryViewSet


router = DefaultRouter()

router.register(
    "entries",
    TimetableEntryViewSet,
    basename="timetable-entry",
)

urlpatterns = router.urls
