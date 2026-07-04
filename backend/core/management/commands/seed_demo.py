from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from core.models import Document, Employee, Patent, Plant, Prospect, Task


class Command(BaseCommand):
    help = "Create demo data for the SolarOps CRM."

    def handle(self, *args, **options):
        Task.objects.all().delete()
        Document.objects.all().delete()
        Patent.objects.all().delete()
        Prospect.objects.all().delete()
        Plant.objects.all().delete()
        Employee.objects.all().delete()

        employees = [
            Employee.objects.create(first_name="Giulia", last_name="Rossi", role="COO", department="operations", email="giulia.rossi@solarops.local", phone="+39 02 1000 1001", availability="busy", workload=82, skills=["operations", "budget", "procurement"]),
            Employee.objects.create(first_name="Marco", last_name="Bianchi", role="Project Manager", department="engineering", email="marco.bianchi@solarops.local", phone="+39 02 1000 1002", availability="available", workload=64, skills=["impianti", "permitting", "cantieri"]),
            Employee.objects.create(first_name="Sara", last_name="Conti", role="Sales Lead", department="sales", email="sara.conti@solarops.local", phone="+39 02 1000 1003", availability="available", workload=58, skills=["B2B", "PPA", "CRM"]),
            Employee.objects.create(first_name="Luca", last_name="Ferrari", role="Innovation Manager", department="rnd", email="luca.ferrari@solarops.local", phone="+39 02 1000 1004", availability="out", workload=45, skills=["storage", "brevetti", "ottimizzazione"]),
            Employee.objects.create(first_name="Elena", last_name="Greco", role="Finance Controller", department="admin", email="elena.greco@solarops.local", phone="+39 02 1000 1005", availability="available", workload=51, skills=["capex", "reporting", "contratti"]),
        ]

        today = timezone.localdate()
        plants = [
            Plant.objects.create(name="Cascina Aurora", client="AgriNova SRL", location="Pavia", capacity_kwp=840, estimated_annual_mwh=1050, capex_eur=890000, status="installation", progress=71, priority=1, start_date=today - timedelta(days=90), target_date=today + timedelta(days=28), project_manager=employees[1], notes="Connessione alla rete in validazione."),
            Plant.objects.create(name="Logistica Nord", client="Magazzini Verdi SPA", location="Bergamo", capacity_kwp=1250, estimated_annual_mwh=1490, capex_eur=1320000, status="permitting", progress=38, priority=2, start_date=today - timedelta(days=45), target_date=today + timedelta(days=90), project_manager=employees[1], notes="Attesa nulla osta comunale."),
            Plant.objects.create(name="Campus Solare", client="EduTech Foundation", location="Bologna", capacity_kwp=410, estimated_annual_mwh=505, capex_eur=430000, status="active", progress=100, priority=4, start_date=today - timedelta(days=210), target_date=today - timedelta(days=30), project_manager=employees[0], notes="Monitoraggio performance sopra forecast."),
            Plant.objects.create(name="Porto Smart Roof", client="BlueDock", location="Genova", capacity_kwp=680, estimated_annual_mwh=790, capex_eur=760000, status="design", progress=24, priority=1, start_date=today - timedelta(days=18), target_date=today + timedelta(days=120), project_manager=employees[1], notes="Studio vento e salinita in corso."),
        ]

        prospects = [
            Prospect.objects.create(company="Hotel Riviera", contact_name="Marta Neri", email="m.neri@rivierahotel.local", phone="+39 0541 200 100", location="Rimini", stage="proposal", probability=62, estimated_value_eur=520000, expected_capacity_kwp=390, next_action="Inviare simulazione risparmio con storage", next_action_date=today + timedelta(days=3), owner=employees[2]),
            Prospect.objects.create(company="Cartiere Alto Po", contact_name="Davide Sala", email="d.sala@altopo.local", phone="+39 011 900 234", location="Torino", stage="negotiation", probability=76, estimated_value_eur=1180000, expected_capacity_kwp=980, next_action="Call con CFO per opzione PPA", next_action_date=today + timedelta(days=1), owner=employees[2]),
            Prospect.objects.create(company="Comune di Valtrebbia", contact_name="Paola Fontana", email="p.fontana@valtrebbia.local", phone="+39 0523 300 010", location="Piacenza", stage="qualified", probability=44, estimated_value_eur=340000, expected_capacity_kwp=260, next_action="Sopralluogo scuola primaria", next_action_date=today + timedelta(days=8), owner=employees[0]),
        ]

        Patent.objects.create(title="Sistema di forecast per degrado pannelli", code="SO-IT-2026-001", status="filed", filing_date=today - timedelta(days=60), owner=employees[3], abstract="Algoritmo per stimare cali produttivi incrociando meteo, inverter e storico manutenzioni.", countries=["IT", "EU"])
        Patent.objects.create(title="Staffa modulare per coperture industriali", code="SO-EU-2025-014", status="examination", filing_date=today - timedelta(days=280), owner=employees[3], abstract="Supporto a posa rapida con regolazione micrometrica dell'inclinazione.", countries=["EU"])
        Patent.objects.create(title="Gateway edge per diagnostica inverter", code="SO-US-2024-006", status="granted", filing_date=today - timedelta(days=650), owner=employees[3], abstract="Dispositivo locale per analisi anomalie e telemetria ad alta frequenza.", countries=["US", "EU"])

        Document.objects.create(title="Template offerta EPC", category="template", version="2.3", url="https://example.com/templates/epc", tags=["sales", "template"], owner=employees[4], summary="Formato standard per offerte chiavi in mano.")
        Document.objects.create(title="Checklist sopralluogo tetto industriale", category="technical", version="1.8", url="https://example.com/docs/checklist", tags=["operations", "safety"], owner=employees[1], summary="Verifiche tecniche prima di progettazione definitiva.")
        Document.objects.create(title="Manuale onboarding tecnici", category="training", version="1.2", url="https://example.com/docs/onboarding", tags=["hr", "training"], owner=employees[0], summary="Percorso base per nuovi tecnici e project manager.")
        Document.objects.create(title="Archivio contratti PPA", category="legal", version="4.0", url="https://example.com/docs/ppa", tags=["legal", "ppa"], owner=employees[4], summary="Repository dei contratti e clausole standard.")

        Task.objects.create(title="Validare schema elettrico Cascina Aurora", status="in_progress", due_date=today + timedelta(days=2), assignee=employees[1], plant=plants[0], notes="Richiesta revisione finale prima ordine quadri.")
        Task.objects.create(title="Preparare report pipeline settimanale", status="todo", due_date=today + timedelta(days=1), assignee=employees[2], prospect=prospects[1], notes="Includere weighted revenue e blocchi commerciali.")
        Task.objects.create(title="Aggiornare registro brevetti", status="blocked", due_date=today + timedelta(days=4), assignee=employees[3], notes="In attesa feedback studio legale.")
        Task.objects.create(title="Inviare richiesta integrazione Comune", status="todo", due_date=today + timedelta(days=6), assignee=employees[1], plant=plants[1], notes="Allegare planimetria aggiornata.")
        Task.objects.create(title="Sopralluogo Hotel Riviera", status="todo", due_date=today + timedelta(days=3), assignee=employees[2], prospect=prospects[0], notes="Portare simulazione ombreggiamenti.")

        self.stdout.write(self.style.SUCCESS("Demo data created."))
