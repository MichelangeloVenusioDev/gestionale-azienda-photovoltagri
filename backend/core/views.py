from django.db.models import Count, Sum
from django.utils import timezone
from rest_framework import filters, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Document, Employee, Patent, Plant, Prospect, Task
from .serializers import (
    DocumentSerializer,
    EmployeeSerializer,
    PatentSerializer,
    PlantSerializer,
    ProspectSerializer,
    TaskSerializer,
)


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["first_name", "last_name", "role", "department", "skills"]
    ordering_fields = ["last_name", "department", "workload"]


class PlantViewSet(viewsets.ModelViewSet):
    queryset = Plant.objects.select_related("project_manager")
    serializer_class = PlantSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "client", "location", "status"]
    ordering_fields = ["priority", "progress", "capacity_kwp", "target_date"]


class ProspectViewSet(viewsets.ModelViewSet):
    queryset = Prospect.objects.select_related("owner")
    serializer_class = ProspectSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["company", "contact_name", "location", "stage"]
    ordering_fields = ["estimated_value_eur", "probability", "next_action_date"]


class PatentViewSet(viewsets.ModelViewSet):
    queryset = Patent.objects.select_related("owner")
    serializer_class = PatentSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "code", "status", "abstract"]
    ordering_fields = ["filing_date", "status"]


class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.select_related("owner")
    serializer_class = DocumentSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "category", "tags", "summary"]
    ordering_fields = ["category", "title", "updated_at"]


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.select_related("assignee", "plant", "prospect")
    serializer_class = TaskSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "status", "notes"]
    ordering_fields = ["due_date", "status", "updated_at"]


@api_view(["GET"])
def dashboard(request):
    today = timezone.localdate()
    plant_status = list(Plant.objects.values("status").annotate(total=Count("id")).order_by("status"))
    prospect_stage = list(Prospect.objects.values("stage").annotate(total=Count("id")).order_by("stage"))

    totals = {
        "employees": Employee.objects.count(),
        "plants": Plant.objects.count(),
        "active_plants": Plant.objects.filter(status="active").count(),
        "prospects": Prospect.objects.exclude(stage__in=["won", "lost"]).count(),
        "open_tasks": Task.objects.exclude(status="done").count(),
        "patents": Patent.objects.count(),
        "capacity_kwp": Plant.objects.aggregate(total=Sum("capacity_kwp"))["total"] or 0,
        "pipeline_eur": Prospect.objects.exclude(stage__in=["won", "lost"]).aggregate(total=Sum("estimated_value_eur"))["total"] or 0,
    }

    upcoming_tasks = TaskSerializer(
        Task.objects.exclude(status="done").filter(due_date__gte=today).order_by("due_date")[:8],
        many=True,
    ).data

    critical_plants = PlantSerializer(
        Plant.objects.exclude(status="active").order_by("priority", "target_date")[:6],
        many=True,
    ).data

    return Response(
        {
            "totals": totals,
            "plant_status": plant_status,
            "prospect_stage": prospect_stage,
            "upcoming_tasks": upcoming_tasks,
            "critical_plants": critical_plants,
        }
    )

