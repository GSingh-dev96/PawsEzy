# PawsEzy

Multi-tenant Django backend for veterinary clinics and pet care businesses (`Clinic` tenancy and role-based `User` management).

## Tech Stack

- **Framework:** Django 5.0
- **Database:** MySQL (`mysqlclient` / `PyMySQL`)
- **Configuration:** `python-dotenv`
- **Media:** Pillow

## Project Structure

- `pawsezy/` — Django project settings, URLs, WSGI/ASGI entrypoints
- `core_app/` — Core multi-tenant `Clinic` and custom `User` models (`super_admin`, `clinic_admin`, `doctor`, `staff`, `client`)

## Local Setup

```bash
git clone https://github.com/harkirat-data/PawsEzy.git
cd PawsEzy
python -m venv venv
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
