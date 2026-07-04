from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    DocumentViewSet,
    EmployeeViewSet,
    PatentViewSet,
    PlantViewSet,
    ProspectViewSet,
    TaskViewSet,
    dashboard,
)


router = DefaultRouter()
router.register("employees", EmployeeViewSet)
router.register("plants", PlantViewSet)
router.register("prospects", ProspectViewSet)
router.register("patents", PatentViewSet)
router.register("documents", DocumentViewSet)
router.register("tasks", TaskViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("dashboard/", dashboard),
]

