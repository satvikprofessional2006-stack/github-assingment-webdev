# GitClone: Developer Portfolio / Repository UI (Django)

**Student:** _name / roll no. / section_

## Objective
A Django website that recreates the look of GitHub using only course topics: apps, views, URLs, templates, models and ORM, CRUD, forms, authentication, static files, admin, a small REST API and Chart.js. It uses its own name and logo and is not affiliated with GitHub.

## Syllabus mapping
| Week | Topic | Where it is used |
|---|---|---|
| 2-3 | Project structure, apps, views, URLs | `github_clone/`, `website/views.py`, `website/urls.py` |
| 4 | Templates | `website/templates/website/` (`base.html` + child pages) |
| 5 | Models and ORM | `website/models.py` (`Repository`), `.filter()`, `.order_by()` |
| 6 | CRUD | `repo_create`, `repo_detail`, `repo_update`, `repo_delete` |
| 7 | Forms and validation | `website/forms.py` (`SignUpForm`, `RepositoryForm`) |
| 8 | Authentication | `signup_view`, `login_view`, `logout_view`, `@login_required` |
| 9 | Static files | `website/static/website/css/style.css`, `js/main.js` |
| 10 | Admin | `website/admin.py` (list_display, list_filter, search_fields) |
| 11 | REST API | `GET/POST /api/repos/`, `DELETE /api/repos/<id>/` |
| 12 | API integration | Home page fetches `/api/repos/` with JavaScript |
| 14 | Charts | Chart.js bar chart on the profile page |

## Pages
`/` Home · `/repositories/` · `/repo/<id>/` · `/user/<username>/` · `/new/` · `/repo/<id>/edit/` · `/repo/<id>/delete/` · `/login/` · `/signup/` · `/about/` · `/contact/` · `/help/` · `/admin/`

## Run
```bash
pip install django
python3 manage.py migrate
python3 manage.py loaddata sample_data      # optional demo users and repositories
python3 manage.py runserver
```
Demo logins (with sample data): `avni`, `octo-labs`, `pixelforge`, password `demo12345`.
Admin: `python3 manage.py createsuperuser`.

## Known limitations
Parts of GitHub that need git itself (real file contents, commits, issues, pull requests) are left out. The file list on a repository page is sample data. The API uses plain `JsonResponse` and is CSRF-exempt for simplicity.
