# School Results Django App

Minimal Django app to record student marks across 4 semesters for fixed subjects, compute per-subject sums and averages (sum of 4 semesters divided by 4), and total of averages.

Setup (recommended)

1. One-step setup: create venv, install deps, run migrations

```bash
./scripts/setup.sh
```

2. Create admin user (if needed)

```bash
source .venv/bin/activate
python manage.py createsuperuser
```

3. Run development server

```bash
./scripts/run.sh 127.0.0.1 8000
```

Open http://127.0.0.1:8000/ to add/list students. Admin is at /admin/.
