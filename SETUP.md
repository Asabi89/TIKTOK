# Quick Setup Guide

## Windows Setup

### 1. Open Command Prompt in Project Folder
```cmd
cd c:\Users\admin\Documents\project\tiktok
```

### 2. Create Virtual Environment
```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```cmd
pip install -r requirements.txt
```

### 4. Run Migrations
```cmd
python manage.py migrate
```

### 5. Create Admin User
```cmd
python manage.py createsuperuser
```
Follow the prompts to create your admin account.

### 6. Start Server
```cmd
python manage.py runserver
```

### 7. Access the Application
- **Website**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

## Project URLs

| URL | Purpose |
|-----|---------|
| `/` | Home page |
| `/create-account/` | Create new account request |
| `/success/<id>/` | Success confirmation |
| `/dashboard/` | View all requests |
| `/request/<id>/` | View request details |
| `/admin/` | Admin panel |

## First Steps

1. Visit http://localhost:8000 to see the home page
2. Click "Get Started" or "Create Your Account Request"
3. Fill out the form with test data
4. Submit to see the success page
5. Go to `/dashboard/` to see your submission
6. Log in to `/admin/` with your superuser credentials to manage requests

## Common Commands

### Run Server
```cmd
python manage.py runserver
```

### Create Migrations (after model changes)
```cmd
python manage.py makemigrations
python manage.py migrate
```

### Create Superuser
```cmd
python manage.py createsuperuser
```

### Shell (Debug/Test)
```cmd
python manage.py shell
```

### Collect Static Files (Production)
```cmd
python manage.py collectstatic
```

## Troubleshooting

### Port 8000 Already in Use
```cmd
python manage.py runserver 8080
```

### Database Error
```cmd
python manage.py migrate
```

### Template Not Found
Make sure you're running from the project root directory with the virtual environment activated.

### Module Not Found
Ensure virtual environment is activated:
```cmd
venv\Scripts\activate
```

## File Structure Created

```
tiktok/
├── config/              # Django configuration
├── apps/accounts/       # Main application
├── theme/              # Theme files
├── templates/          # HTML templates
├── manage.py           # Django CLI
├── requirements.txt    # Dependencies
├── README.md           # Full documentation
└── SETUP.md            # This file
```

## Technologies Used

- **Django 4.2.7** - Backend framework
- **Tailwind CSS (CDN)** - Styling
- **SQLite** - Database
- **HTML5 + JavaScript** - Frontend

## Next Steps

1. **Customize Colors**: Edit color values in `templates/base.html`
2. **Add Features**: Modify forms in `apps/accounts/forms.py`
3. **Update Content**: Edit text in template files
4. **Deploy**: Follow deployment instructions in README.md
