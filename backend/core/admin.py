from django.contrib import admin

from .models import Document, Employee, Patent, Plant, Prospect, Task


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "role", "department", "availability", "workload")
    list_filter = ("department", "availability")
    search_fields = ("first_name", "last_name", "email", "role")


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ("name", "client", "location", "capacity_kwp", "status", "progress", "priority")
    list_filter = ("status", "priority")
    search_fields = ("name", "client", "location")


@admin.register(Prospect)
class ProspectAdmin(admin.ModelAdmin):
    list_display = ("company", "contact_name", "stage", "probability", "estimated_value_eur", "next_action_date")
    list_filter = ("stage",)
    search_fields = ("company", "contact_name", "email")


admin.site.register(Patent)
admin.site.register(Document)
admin.site.register(Task)

