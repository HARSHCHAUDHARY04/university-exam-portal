# University Exam Form Portal

A simple Django web application that allows students to login and fill out exam forms.

## Features

- User authentication (login/logout)
- Student dashboard with welcome info
- Exam form with fields: Full Name, Course, Year, Address, Phone Number
- Form data saved to SQLite database
- Success confirmation page after submission

## Prerequisites

- Python 3.8 or higher
- Django 6.0+

## Installation

1. Navigate to the project directory:
   ```bash
   cd "Django project"
   ```

2. Install Django (if not already installed):
   ```bash
   pip install django
   ```

3. Run database migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Create a superuser and test user:
   ```bash
   python manage.py createsuperuser
   ```
   Or use the existing credentials below.

## Running the Application

1. Start the development server:
   ```bash
   python manage.py runserver
   ```

2. Open your browser and go to:
   - **http://127.0.0.1:8000/** - Main application
   - **http://127.0.0.1:8000/admin/** - Admin panel

## Login Credentials

| Username | Password | Role |
|----------|----------|------|
| admin | admin123 | Superuser |
| student1 | pass123 | Student |

## Project Structure

```
Django project/
├── manage.py
├── university_portal/
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py               # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── exam_portal/
│   ├── __init__.py
│   ├── models.py             # ExamFormEntry model
│   ├── forms.py              # ExamForm form class
│   ├── views.py              # View functions
│   ├── urls.py               # App URL patterns
│   ├── admin.py
│   ├── apps.py
│   ├── tests.py
│   └── migrations/
│       └── 0001_initial.py   # Database migration
└── templates/exam_portal/
    ├── base.html             # Base template with navbar
    ├── login.html            # Login page
    ├── dashboard.html        # Student dashboard
    ├── fill_form.html        # Exam form page
    └── success.html           # Success confirmation page
```

## URL Routes

| URL | View | Description |
|-----|------|-------------|
| `/` | dashboard | Student dashboard (requires login) |
| `/login/` | login | Login page |
| `/logout/` | logout | Logout and redirect to login |
| `/fill-form/` | fill_form | Exam form page (requires login) |
| `/success/` | success | Form submission success page |

## Database Model

**ExamFormEntry**

| Field | Type | Description |
|-------|------|-------------|
| id | AutoField | Primary key |
| full_name | CharField(100) | Student's full name |
| course | CharField(100) | Course name |
| year | CharField(20) | Year of study |
| address | TextField | Student's address |
| phone_number | CharField(15) | Contact phone number |
| submitted_at | DateTimeField | Auto timestamp on creation |

## How It Works

1. **Login**: User enters username and password on the login page
2. **Dashboard**: After successful login, user sees welcome message and "Fill Exam Form" button
3. **Fill Form**: User fills in exam details and submits
4. **Success**: Form data is saved to database and success page is displayed
5. **Logout**: User can logout from any page using the logout button in navbar

## Technologies Used

- **Django 6.0** - Web framework
- **SQLite** - Database
- **Bootstrap 5** - Frontend styling
- **Django Auth** - Built-in authentication

## Creating New Users

To create a new student user via admin panel:

1. Go to `/admin/`
2. Login with admin credentials
3. Click on "Users" → "Add User"
4. Fill in username and password

Or via command line:
```bash
python manage.py shell
```
```python
from django.contrib.auth.models import User
User.objects.create_user('username', 'email@example.com', 'password')
```
