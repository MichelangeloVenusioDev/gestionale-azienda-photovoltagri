# Gestionale Aziendale Photovoltagri

Gestionale aziendale per imprese fotovoltaiche: monitora impianti, risorse, prospect commerciali, documentazione, attività operative e reporting.

## Stack

- Backend: Django 5, Django REST Framework, SQLite in sviluppo
- Frontend: Vue 3, Vite, Vue Router, Chart.js
- Struttura pronta per GitHub con `.gitignore`, `.env.example` e dati demo

## Avvio rapido

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

API disponibili su `http://127.0.0.1:8000/api/`.

### Frontend

In un secondo terminale:

```bash
cd frontend
npm install
npm run dev
```

App disponibile su `http://localhost:5173`.

## Cosa include

- Dashboard direzionale con KPI, pipeline commerciale, stato impianti e grafici.
- Sezione dipendenti con ruoli, disponibilita, workload e contatti.
- Sezione nuovi impianti con priorita, avanzamento, CAPEX, produzione stimata e project manager.
- Sezione prospect con fasi commerciali, probabilita, valore e prossime azioni.
- Stato brevetti e innovazioni aziendali.
- Documentazione e risorse con categorie, tag, versioni e proprietari.
- Attivita operative collegate a dipendenti, impianti e prospect.

## Variabili ambiente

Copia `backend/.env.example` in `backend/.env` se vuoi personalizzare la configurazione.

## Upload su GitHub

```bash
git init
git add .
git commit -m "Initial gestionale aziendale photovoltagri"
git branch -M main
git remote add origin https://github.com/TUO-UTENTE/gestionale-aziendale-photovoltagri.git
git push -u origin main
```
