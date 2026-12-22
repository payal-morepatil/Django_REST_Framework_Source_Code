# Django REST Framework (DRF) - Employee API

Source code for the **Tech Amplifiers Django REST Framework reference notes**.
It builds an Employee Management API on the same models used in Django Modules 1 to 4
(Department, Skill, Employee, EmployeeProfile).

The same API is built in four ways so students can compare them:

| Approach | URL prefix | File |
|---|---|---|
| Function-based views (`@api_view`) | `/api/fbv/employees/` | `employees/api_fbv.py` |
| Class-based views (`APIView`) | `/api/cbv/employees/` | `employees/api_cbv.py` |
| Generic views | `/api/generic/employees/` | `employees/api_generic.py` |
| ViewSets and Router (recommended) | `/api/employees/` | `employees/api_viewsets.py` |

Extra endpoints: `/api/departments/` (read-only), `/api/secure-employees/` (token needed to change data),
`/api/auth/token/` (get a token) and `/api/` (API root).

## Run in PyCharm (Windows)

Open the folder that contains `manage.py` in PyCharm, then open **View > Tool Windows > Terminal** (Command Prompt).

```
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python manage.py makemigrations employees
python manage.py migrate
python manage.py seed_employees
python manage.py test
python manage.py runserver
```

Open http://127.0.0.1:8000/api/ in the browser. To use the token endpoints, run
`python manage.py createsuperuser` once and use that username and password.

## Folder structure

```
manage.py
requirements.txt
employee_project/   settings.py, urls.py, wsgi.py, asgi.py
employees/          models.py, serializers.py, api_*.py, api_urls.py, tests.py, admin.py
employees/management/commands/seed_employees.py
```

`db.sqlite3` and `venv/` are not uploaded (see `.gitignore`). Each student creates them locally.
