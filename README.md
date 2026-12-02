# Django OnlineCourse starter

A starter Django app created from the visible assignment requirements. It includes course, lesson, question, choice, and submission models; Django admin configuration; course detail and exam result templates; and submit/result views.

## App files
- `onlinecourse/models.py`
- `onlinecourse/admin.py`
- `onlinecourse/views.py`
- `onlinecourse/urls.py`
- `onlinecourse/templates/onlinecourse/course_details_bootstrap.html`

## Setup
1. Install Django: `python -m pip install django`
2. Create a Django project: `django-admin startproject config .`
3. Add `onlinecourse` to `INSTALLED_APPS` in `config/settings.py`.
4. Include the app URLs in the project URL configuration: `path("", include("onlinecourse.urls"))`.
5. Set `TEMPLATES[0]["DIRS"]` or use app templates (APP_DIRS=True), then create a `base.html` template that loads Bootstrap.
6. Run `python manage.py makemigrations onlinecourse`, `python manage.py migrate`, and `python manage.py createsuperuser`.

Note: This is a starter implementation inferred from the task descriptions, not an exact reproduction of any unavailable course starter code or rubric. Review and run it locally before submitting.
