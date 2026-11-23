# GitClone: Developer Portfolio & Repository UI (Django)

## Overview
GitClone is a Django web application that recreates the GitHub user interface, including the landing page, developer profile page, repository listing with search and filters, user authentication, and Django Admin management.

## Technologies Used
- **Backend:** Python, Django
- **Database:** SQLite (`db.sqlite3`)
- **Frontend:** HTML5 (Django Templates), CSS3

## Main Features
- **Home Page (`/`):** Landing page displaying recent repository updates and featured repositories from the database.
- **Developer Profile (`/user/<username>/`):** Shows the user's profile sidebar, popular repositories, contribution grid, and recent activity.
- **Repositories Page (`/repositories/`):** Lists repositories with search by name (`q`), filter by programming language (`language`), and sorting (`updated`, `name`, `stars`).
- **Authentication (`/signup/`, `/login/`, `/logout/`):** User registration using `SignUpForm` (with duplicate-email validation), login using Django's `AuthenticationForm`, and logout.
- **Admin Panel (`/admin/`):** Customized Django Admin interface to add, edit, filter, and delete `Repository` records.

## Project Structure
- `github_clone/` — Main Django project configuration (`settings.py`, `urls.py`).
- `website/models.py` — `Repository` model linked to Django's built-in `User` model.
- `website/views.py` — View functions for the 5 pages and logout action.
- `website/forms.py` — `SignUpForm` extending `UserCreationForm`.
- `website/admin.py` — Admin configuration for `Repository`.
- `website/templates/website/` — `base.html` and the 5 page templates (`home.html`, `profile.html`, `repo_list.html`, `login.html`, `signup.html`).
- `website/static/website/` — CSS files (`style.css`, `home.css`, `profile.css`, `repo_list.css`, `auth.css`) and local images/video.

## How to Run Locally
```bash
pip install django
python3 manage.py migrate
python3 manage.py loaddata sample_data
python3 manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

### Demo Login (from `sample_data.json`)
- **Usernames:** `avni`, `octo-labs`, `pixelforge`
- **Password:** `demo12345`

### Running Tests
```bash
python3 manage.py test
```
