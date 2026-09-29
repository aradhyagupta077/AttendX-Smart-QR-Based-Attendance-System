from rest_framework.routers import DefaultRouter

from .views import (
    CollegeViewSet,
    CompanyViewSet,
    DepartmentViewSet,
)


router = DefaultRouter()

router.register("companies", CompanyViewSet, basename="company")
router.register("colleges", CollegeViewSet, basename="college")
router.register("departments", DepartmentViewSet, basename="department")


urlpatterns = router.urls
