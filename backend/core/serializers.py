from rest_framework import serializers

from .models import Document, Employee, Patent, Plant, Prospect, Task


class EmployeeSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = "__all__"

    def get_full_name(self, obj):
        return str(obj)


class PlantSerializer(serializers.ModelSerializer):
    project_manager_name = serializers.CharField(source="project_manager.__str__", read_only=True)

    class Meta:
        model = Plant
        fields = "__all__"


class ProspectSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.__str__", read_only=True)
    weighted_value = serializers.SerializerMethodField()

    class Meta:
        model = Prospect
        fields = "__all__"

    def get_weighted_value(self, obj):
        return round(float(obj.estimated_value_eur) * obj.probability / 100, 2)


class PatentSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.__str__", read_only=True)

    class Meta:
        model = Patent
        fields = "__all__"


class DocumentSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.__str__", read_only=True)

    class Meta:
        model = Document
        fields = "__all__"


class TaskSerializer(serializers.ModelSerializer):
    assignee_name = serializers.CharField(source="assignee.__str__", read_only=True)
    plant_name = serializers.CharField(source="plant.name", read_only=True)
    prospect_company = serializers.CharField(source="prospect.company", read_only=True)

    class Meta:
        model = Task
        fields = "__all__"

