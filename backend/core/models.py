from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Employee(TimeStampedModel):
    class Department(models.TextChoices):
        OPERATIONS = "operations", "Operations"
        SALES = "sales", "Sales"
        ENGINEERING = "engineering", "Engineering"
        ADMIN = "admin", "Administration"
        RND = "rnd", "R&D"

    class Availability(models.TextChoices):
        AVAILABLE = "available", "Available"
        BUSY = "busy", "Busy"
        OUT = "out", "Out of office"

    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    role = models.CharField(max_length=120)
    department = models.CharField(max_length=32, choices=Department.choices)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=40, blank=True)
    availability = models.CharField(max_length=24, choices=Availability.choices, default=Availability.AVAILABLE)
    workload = models.PositiveSmallIntegerField(default=40)
    skills = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Plant(TimeStampedModel):
    class Status(models.TextChoices):
        FEASIBILITY = "feasibility", "Feasibility"
        DESIGN = "design", "Design"
        PERMITTING = "permitting", "Permitting"
        INSTALLATION = "installation", "Installation"
        COMMISSIONING = "commissioning", "Commissioning"
        ACTIVE = "active", "Active"
        MAINTENANCE = "maintenance", "Maintenance"

    name = models.CharField(max_length=160)
    client = models.CharField(max_length=160)
    location = models.CharField(max_length=180)
    capacity_kwp = models.DecimalField(max_digits=10, decimal_places=2)
    estimated_annual_mwh = models.DecimalField(max_digits=10, decimal_places=2)
    capex_eur = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=32, choices=Status.choices)
    progress = models.PositiveSmallIntegerField(default=0)
    priority = models.PositiveSmallIntegerField(default=3)
    start_date = models.DateField(null=True, blank=True)
    target_date = models.DateField(null=True, blank=True)
    project_manager = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name="managed_plants")
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["priority", "-updated_at"]

    def __str__(self):
        return self.name


class Prospect(TimeStampedModel):
    class Stage(models.TextChoices):
        LEAD = "lead", "Lead"
        QUALIFIED = "qualified", "Qualified"
        PROPOSAL = "proposal", "Proposal"
        NEGOTIATION = "negotiation", "Negotiation"
        WON = "won", "Won"
        LOST = "lost", "Lost"

    company = models.CharField(max_length=160)
    contact_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=160)
    stage = models.CharField(max_length=32, choices=Stage.choices, default=Stage.LEAD)
    probability = models.PositiveSmallIntegerField(default=20)
    estimated_value_eur = models.DecimalField(max_digits=12, decimal_places=2)
    expected_capacity_kwp = models.DecimalField(max_digits=10, decimal_places=2)
    next_action = models.CharField(max_length=220, blank=True)
    next_action_date = models.DateField(null=True, blank=True)
    owner = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name="prospects")

    class Meta:
        ordering = ["next_action_date", "-estimated_value_eur"]

    def __str__(self):
        return self.company


class Patent(TimeStampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        FILED = "filed", "Filed"
        EXAMINATION = "examination", "Examination"
        GRANTED = "granted", "Granted"
        EXPIRED = "expired", "Expired"

    title = models.CharField(max_length=180)
    code = models.CharField(max_length=60, unique=True)
    status = models.CharField(max_length=32, choices=Status.choices)
    filing_date = models.DateField(null=True, blank=True)
    owner = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name="patents")
    abstract = models.TextField(blank=True)
    countries = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ["-filing_date", "title"]

    def __str__(self):
        return self.title


class Document(TimeStampedModel):
    class Category(models.TextChoices):
        TECHNICAL = "technical", "Technical"
        LEGAL = "legal", "Legal"
        FINANCE = "finance", "Finance"
        TRAINING = "training", "Training"
        TEMPLATE = "template", "Template"

    title = models.CharField(max_length=180)
    category = models.CharField(max_length=32, choices=Category.choices)
    version = models.CharField(max_length=20, default="1.0")
    url = models.URLField(blank=True)
    tags = models.JSONField(default=list, blank=True)
    owner = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name="documents")
    summary = models.TextField(blank=True)

    class Meta:
        ordering = ["category", "title"]

    def __str__(self):
        return self.title


class Task(TimeStampedModel):
    class Status(models.TextChoices):
        TODO = "todo", "To do"
        IN_PROGRESS = "in_progress", "In progress"
        BLOCKED = "blocked", "Blocked"
        DONE = "done", "Done"

    title = models.CharField(max_length=180)
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.TODO)
    due_date = models.DateField(null=True, blank=True)
    assignee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name="tasks")
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, null=True, blank=True, related_name="tasks")
    prospect = models.ForeignKey(Prospect, on_delete=models.CASCADE, null=True, blank=True, related_name="tasks")
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["due_date", "status"]

    def __str__(self):
        return self.title

