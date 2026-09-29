from rest_framework.routers import DefaultRouter

from .views import StudentProfileViewSet, TeacherProfileViewSet


router = DefaultRouter()

router.register(
    "students",
    StudentProfileViewSet,
    basename="student-profile",
)

router.register(
    "teachers",
    TeacherProfileViewSet,
    basename="teacher-profile",
)

urlpatterns = router.urls
