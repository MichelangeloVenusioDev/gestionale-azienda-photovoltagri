# Generated for SolarOps CRM.
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Employee",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("first_name", models.CharField(max_length=80)),
                ("last_name", models.CharField(max_length=80)),
                ("role", models.CharField(max_length=120)),
                ("department", models.CharField(choices=[("operations", "Operations"), ("sales", "Sales"), ("engineering", "Engineering"), ("admin", "Administration"), ("rnd", "R&D")], max_length=32)),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("phone", models.CharField(blank=True, max_length=40)),
                ("availability", models.CharField(choices=[("available", "Available"), ("busy", "Busy"), ("out", "Out of office")], default="available", max_length=24)),
                ("workload", models.PositiveSmallIntegerField(default=40)),
                ("skills", models.JSONField(blank=True, default=list)),
            ],
            options={"ordering": ["last_name", "first_name"]},
        ),
        migrations.CreateModel(
            name="Document",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=180)),
                ("category", models.CharField(choices=[("technical", "Technical"), ("legal", "Legal"), ("finance", "Finance"), ("training", "Training"), ("template", "Template")], max_length=32)),
                ("version", models.CharField(default="1.0", max_length=20)),
                ("url", models.URLField(blank=True)),
                ("tags", models.JSONField(blank=True, default=list)),
                ("summary", models.TextField(blank=True)),
                ("owner", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="documents", to="core.employee")),
            ],
            options={"ordering": ["category", "title"]},
        ),
        migrations.CreateModel(
            name="Patent",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=180)),
                ("code", models.CharField(max_length=60, unique=True)),
                ("status", models.CharField(choices=[("draft", "Draft"), ("filed", "Filed"), ("examination", "Examination"), ("granted", "Granted"), ("expired", "Expired")], max_length=32)),
                ("filing_date", models.DateField(blank=True, null=True)),
                ("abstract", models.TextField(blank=True)),
                ("countries", models.JSONField(blank=True, default=list)),
                ("owner", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="patents", to="core.employee")),
            ],
            options={"ordering": ["-filing_date", "title"]},
        ),
        migrations.CreateModel(
            name="Plant",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("name", models.CharField(max_length=160)),
                ("client", models.CharField(max_length=160)),
                ("location", models.CharField(max_length=180)),
                ("capacity_kwp", models.DecimalField(decimal_places=2, max_digits=10)),
                ("estimated_annual_mwh", models.DecimalField(decimal_places=2, max_digits=10)),
                ("capex_eur", models.DecimalField(decimal_places=2, max_digits=12)),
                ("status", models.CharField(choices=[("feasibility", "Feasibility"), ("design", "Design"), ("permitting", "Permitting"), ("installation", "Installation"), ("commissioning", "Commissioning"), ("active", "Active"), ("maintenance", "Maintenance")], max_length=32)),
                ("progress", models.PositiveSmallIntegerField(default=0)),
                ("priority", models.PositiveSmallIntegerField(default=3)),
                ("start_date", models.DateField(blank=True, null=True)),
                ("target_date", models.DateField(blank=True, null=True)),
                ("notes", models.TextField(blank=True)),
                ("project_manager", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="managed_plants", to="core.employee")),
            ],
            options={"ordering": ["priority", "-updated_at"]},
        ),
        migrations.CreateModel(
            name="Prospect",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("company", models.CharField(max_length=160)),
                ("contact_name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("phone", models.CharField(blank=True, max_length=40)),
                ("location", models.CharField(max_length=160)),
                ("stage", models.CharField(choices=[("lead", "Lead"), ("qualified", "Qualified"), ("proposal", "Proposal"), ("negotiation", "Negotiation"), ("won", "Won"), ("lost", "Lost")], default="lead", max_length=32)),
                ("probability", models.PositiveSmallIntegerField(default=20)),
                ("estimated_value_eur", models.DecimalField(decimal_places=2, max_digits=12)),
                ("expected_capacity_kwp", models.DecimalField(decimal_places=2, max_digits=10)),
                ("next_action", models.CharField(blank=True, max_length=220)),
                ("next_action_date", models.DateField(blank=True, null=True)),
                ("owner", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="prospects", to="core.employee")),
            ],
            options={"ordering": ["next_action_date", "-estimated_value_eur"]},
        ),
        migrations.CreateModel(
            name="Task",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=180)),
                ("status", models.CharField(choices=[("todo", "To do"), ("in_progress", "In progress"), ("blocked", "Blocked"), ("done", "Done")], default="todo", max_length=32)),
                ("due_date", models.DateField(blank=True, null=True)),
                ("notes", models.TextField(blank=True)),
                ("assignee", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="tasks", to="core.employee")),
                ("plant", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="tasks", to="core.plant")),
                ("prospect", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="tasks", to="core.prospect")),
            ],
            options={"ordering": ["due_date", "status"]},
        ),
    ]
