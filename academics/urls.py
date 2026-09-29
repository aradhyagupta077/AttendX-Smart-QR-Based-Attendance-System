from rest_framework.routers import DefaultRouter

from .views import (
    StudentEnrollmentViewSet,
    TeacherSubjectAssignmentViewSet,
)


router = DefaultRouter()

router.register(
    "enrollments",
    StudentEnrollmentViewSet,
    basename="student-enrollment",
)

router.register(
    "teacher-assignments",
    TeacherSubjectAssignmentViewSet,
    basename="teacher-subject-assignment",
)

urlpatterns = router.urls
