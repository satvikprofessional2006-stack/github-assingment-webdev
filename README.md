# GitHub Clone - Web Development Project

**Student Details:**

| S.No. | Student Name | Roll Number | 
| :---: | :--- | :---: | :---: |
| 1 | Satvik Kesarwani | 2502140110 | 
| 2 | Avni Bhambani | 2502140017 | 
| 3 | Sanjhal Jain | 2502140108 | 
| 4 | Vani Yadav | 2502140090 | 
| 5 | Abhishek Dubey | 2502140006 |

---

## Project Objective
The main goal of this assignment is to develop a functional multi-page web application using Django that mimics the core features and design of GitHub. Through this project, we aimed to learn:
- How to structure a Django project following the Model-Template-View (MTV) pattern.
- Handling database records using Django ORM and SQLite.
- Implementing user registration, session-based authentication, and protected views.
- Designing responsive, modern user interfaces with custom HTML and CSS.

---

## Website Theme / Reference
- **Theme:** Software development platform and repository showcase.
- **Reference Website:** [GitHub](https://github.com/) (`https://github.com`)
- **Inspiration:** We recreated GitHub's modern dark theme for developer profiles and repository explorer, alongside the vibrant marketing landing page.

---

## Features and Page Descriptions

### 1. Home Page (`/`)
- Landing page inspired by GitHub's homepage with a hero video demonstration and interactive walkthrough tabs.
- Features carousel showing platform highlights (GitClone Platform, Copilot tools, etc.).
- Activity counter and live preview tiles of top-starred repositories pulled directly from the database.
- Responsive top navbar with dropdown menus and search shortcut.

### 2. Repositories Page (`/repositories/` or `/products/`)
- Search bar that filters repositories in real time by name.
- Filter dropdown to view repositories by programming language (Python, JavaScript, HTML, CSS, etc.).
- Sort options to organize repos by most stars or most recently updated.
- Each repository card displays its visibility tag, description, language dot, star count, and updated date.

### 3. User Profile Page (`/user/<username>/` or `/product/<username>/`)
- GitHub-style developer profile layout with avatar, username, and bio.
- Pinned / Popular repositories section showing top repos created by the user.
- Interactive 52-week contribution activity graph (heat map calendar grid).
- Contribution timeline displaying repository creation events.

### 4. Authentication (Login & Signup)
- **Sign In (`/login/`):** Clean centered login box with GitHub logo, input validation, and error messages for invalid credentials.
- **Sign Up (`/signup/`):** User registration form with password confirmation checks. Automatically signs the user in and redirects to their new profile on success.
- **Sign Out (`/logout/`):** Session termination with feedback message and redirect to homepage.

### 5. Django Admin Dashboard (`/admin/`)
- Allows authorized staff/admin to manage users and repository records (create, edit, or delete repositories).

---

## Navigation Flow

```text
                        ┌──────────────────┐
                        │    Home Page     │
                        │       (/)        │
                        └────────┬─────────┘
                                 │
     ┌───────────────────┬───────┴────────┬───────────────────┐
     ▼                   ▼                ▼                   ▼
┌──────────────┐   ┌────────────┐   ┌─────────────┐   ┌───────────────┐
│ Repositories │   │  Sign In   │   │   Sign Up   │   │  User Profile │
│(/repositories│   │  (/login/) │   │  (/signup/) │   │(/user/<name>/)│
└──────────────┘   └─────┬──────┘   └──────┬──────┘   └───────────────┘
                         │                 │
                         └────────►────────┴───► (Redirects to Profile)
```

- Visitors can browse the **Home page** and **Repositories list** without logging in.
- Clicking any username or repository creator opens their public **Profile page**.
- Creating an account or signing in directs users to their personal profile where their created repositories are displayed.
- The top search bar is accessible from any page (pressing `/` immediately focuses it).

---

## Technologies Used
- **Backend Framework:** Python 3 & Django 6.1
- **Database:** SQLite3 (default relational database)
- **Frontend:** Semantic HTML5, CSS3 (Flexbox, CSS Grid, Custom Variables)
- **JavaScript:** Vanilla JavaScript (ES6) for keyboard shortcuts, search focus, and video tab sync
- **Branding & Assets:** Official GitHub Octocat SVG mark, WebP optimized graphics

---

## Django Project Structure

```text
my_website/
├── manage.py
├── db.sqlite3
├── README.md
├── my_website/                  # Project configuration folder
│   ├── settings.py              # App settings, DB config & middleware
│   ├── urls.py                  # Root URL declarations
│   ├── wsgi.py                  # WSGI web server entry point
│   └── asgi.py                  # ASGI configuration
└── website/                     # Main Django application
    ├── models.py                # Repository database model
    ├── views.py                 # View functions (home, profile, repos, auth)
    ├── urls.py                  # App-level routing
    ├── forms.py                 # Registration & profile forms
    ├── admin.py                 # Django admin registrations
    ├── tests.py                 # Unit tests for views and queries
    ├── templates/website/       # HTML templates
    │   ├── base.html            # Master layout with navbars and footers
    │   ├── home.html            # Landing page
    │   ├── repo_list.html       # Repository explorer
    │   ├── products.html        # Alias for repository list
    │   ├── profile.html         # User profile & contribution graph
    │   ├── product_detail.html  # Alias for profile view
    │   ├── login.html           # Sign in page
    │   └── signup.html          # Registration page
    └── static/website/          # Static assets
        ├── css/                 # Stylesheets (style.css, home.css, profile.css, etc.)
        ├── js/                  # JavaScript files (main.js)
        └── images/              # Hero videos, vector SVGs and platform webp images
```

---

## How to Run the Project

### 1. Requirements
Make sure Python 3.10+ and pip are installed on your machine.

### 2. Install Dependencies
```bash
pip install django
```

### 3. Run Database Migrations
```bash
python3 manage.py migrate
```

### 4. Start the Development Server
```bash
python3 manage.py runserver
```

Open your browser and navigate to: **`http://127.0.0.1:8000/`**

### 5. Demo Accounts
You can test the site using these pre-populated test users:
- **Usernames:** `avni`, `satvik`, `sanjhal`, `vani`, `abhishek`
- **Password:** `pass12345`

### 6. Running Tests
To run the automated test suite:
```bash
python3 manage.py test
```

---

## Screenshots

> *Tip: Place your screenshots inside `website/static/website/images/` and verify the file paths below.*

1. **Home Page**
   ![Home Page](website/static/website/images/screenshot-home.png)

2. **Repositories Page with Search & Filters**
   ![Repositories](website/static/website/images/screenshot-repos.png)

3. **User Profile & Contribution Graph**
   ![User Profile](website/static/website/images/screenshot-profile.png)

4. **Sign In Page**
   ![Login Page](website/static/website/images/screenshot-login.png)

---

## Known Limitations / Future Improvements
- **Git Backend Integration:** Currently, repositories are stored as database entries. A future version could integrate Git CLI or libgit2 to allow actual `git clone` and `git push` over HTTP/SSH.
- **Dynamic Contribution Heatmap:** The contribution graph currently renders activity from a predefined matrix for demo accounts; this can be upgraded to dynamically calculate commits made in the past 365 days.
- **Profile Customization:** Allow users to upload custom avatar profile pictures and edit their bio directly from a settings panel.
- **Pagination:** As the database grows, adding Django Paginator to split repository results across multiple pages would improve load performance.
