# FocusFlow – Take Control of Your Screen Time

FocusFlow is a web-based screen-time management system designed to help college students become more aware of their daily activities and manage their time effectively.

The system allows students to manually record productive and distracting activities and manage their activity records through a simple dashboard.

## Live Deployment

**Deployment Link:** https://focusflow-acebedo-ryan-g6.onrender.com

**GitHub Repository:** https://github.com/ryaaanzi/FocusFlow-Acebedo-Ryan-G6

The application is deployed using Render and uses Supabase PostgreSQL as its hosted database.

## Core Features

### Account Management
- Student registration and login.
- User logout.
- Student and Admin role-based dashboards.
- User profile viewing and updating.
- Protected pages based on account roles.

### Manual Activity Tracker
- Create activity records.
- View recorded activities.
- Update existing activity records.
- Delete activity records.
- Categorize activities as Productive or Distracting.
- Record activity name, duration, date and time, and optional notes.
- Validate required fields and activity duration.
- Restrict activity records to their respective owners.
- Prevent Admin accounts from accessing the Student Activity Tracker.

## Technologies Used

- Python
- Django
- HTML and CSS
- PostgreSQL
- Supabase PostgreSQL
- psycopg
- python-dotenv
- Gunicorn
- WhiteNoise
- Render

## Project Requirements

- Python 3.12 or compatible version
- PostgreSQL database
- Git

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ryaaanzi/FocusFlow-Acebedo-Ryan-G6.git
cd FocusFlow-Acebedo-Ryan-G6
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Configure the required Django secret key and PostgreSQL connection settings using your own credentials.

The database environment variables used by the project are:

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `CSRF_TRUSTED_ORIGINS`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`

Keep your `.env` file private. Do not commit or upload it to GitHub.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/accounts/login/

If port 8000 is unavailable, use another port:

```bash
python manage.py runserver 8001
```

Then open:

http://127.0.0.1:8001/accounts/login/

## Manual Activity Tracker Usage

1. Log in using a Student account.
2. Open the Student Dashboard.
3. Select **Open Activity Tracker**.
4. Add a productive or distracting activity.
5. View, edit, or delete your activity records.

Each student can only access their own activity records.

## Test Accounts

The following accounts are provided for system demonstration and testing:

| Role | Username | Password |
|---|---|---|
| Student | potatocornerist | [bobamilkteagodz] |
| Admin | TheAdmiral | [testingpasswordforadmin] |

Keep the test passwords private and replace the placeholders before final submission. These are demonstration accounts, not personal production accounts.

## Deployment Information

**Hosting Platform:** Render

**Database:** Supabase PostgreSQL

**Production Branch:** `main`

**Build Command:**
```bash
bash build.sh
```

**Start Command:**
```bash
python manage.py migrate && gunicorn config.wsgi:application
```

Production environment variables and database credentials are configured through the Render dashboard. Secret values are not stored in the repository.

## Project Scope and Limitations

FocusFlow currently uses manually entered activity records. Automatic device-wide screen-time tracking, automatic application blocking, Daily and Weekly Goals, Focus Timer, Break Reminder, and advanced Progress Dashboard functionality are not implemented in the current version.

These features may be considered for future development.

## Repository

GitHub: https://github.com/ryaaanzi/FocusFlow-Acebedo-Ryan-G6

Live Application: https://focusflow-acebedo-ryan-g6.onrender.com