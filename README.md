# GitHub Clone - Django Web Development Assignment

This is our web development project built using Python and Django. We recreated the GitHub user interface, including the landing page, user profile page, repositories list page, and login/signup pages.

## Tech Stack
- Python and Django
- SQLite3 (default Django database)
- HTML and CSS

## Pages Included
1. **Home Page (`/`)** - Main landing page showing recent repository activity and featured repositories.
2. **Profile Page (`/user/<username>/`)** - Shows the user profile, popular repositories, contribution graph, and activity section.
3. **Repositories Page (`/repositories/`)** - Displays the repositories list where we can search by name, filter by language, and sort by name or stars.
4. **Login Page (`/login/`)** - Allows existing users to sign in.
5. **Sign Up Page (`/signup/`)** - Form to create a new account and redirect to the user profile.
6. **Admin Panel (`/admin/`)** - Django admin panel used to add, edit, or delete repositories in the database.

## How to Run the Project

1. Install Django:
```bash
pip install django
```

2. Run migrations:
```bash
python3 manage.py migrate
```

3. Start the development server:
```bash
python3 manage.py runserver
```

4. Open `http://127.0.0.1:8000/` in the browser.

## Demo Login Details
- **Usernames:** `avni`, `satvik`, `sanjhal`, `vani`, `abhishek`
- **Password:** `pass12345`

## Running Tests
```bash
python3 manage.py test
```
