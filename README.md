# Creator Suite - TikTok & YouTube Account Setup Service

A Django-based web application that helps users create and optimize their TikTok and YouTube accounts. Features a modern, responsive design with Tailwind CSS (via CDN) and dark mode support.

## Color Scheme
- **Space Gray**: #1a1a1a (Dark backgrounds)
- **Dark Green**: #1B5E20 (Primary brand color)
- **Light Green**: #2E7D32 (Secondary/hover state)
- **White**: Background for light mode
- **Black**: Text and accents

## Features
- **Account Creation Form**: Collect user information for account setup
- **Platform Selection**: Support for TikTok, YouTube, or both
- **Responsive Design**: Works perfectly on mobile, tablet, and desktop
- **Dark Mode**: Built-in dark theme toggle with localStorage persistence
- **Admin Dashboard**: Manage all account requests
- **Request Tracking**: View detailed status of each request
- **Professional UI**: Modern gradient backgrounds, smooth transitions, and animations

## Tech Stack
- **Backend**: Django 4.2.7
- **Frontend**: HTML5 + Tailwind CSS (CDN) + Vanilla JavaScript
- **Database**: SQLite (default, upgradeable to PostgreSQL)
- **Styling**: Tailwind CSS CDN with custom theme configuration

## Installation

### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On macOS/Linux
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Apply Migrations
```bash
python manage.py migrate
```

### 4. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```

### 5. Run Development Server
```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## Project Structure
```
tiktok/
├── config/                 # Django settings & URL routing
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── __init__.py
├── apps/
│   ├── accounts/          # Main app for account management
│   │   ├── models.py      # AccountRequest model
│   │   ├── forms.py       # Form with Tailwind styling
│   │   ├── views.py       # Views for all pages
│   │   ├── urls.py        # URL routing
│   │   ├── admin.py       # Admin customization
│   │   └── apps.py
│   └── __init__.py
├── theme/                 # Theme configuration
│   ├── tailwind.config.js # Tailwind config (for reference)
│   ├── apps.py
│   └── __init__.py
├── templates/             # HTML templates
│   ├── base.html         # Base template with navigation & footer
│   ├── home.html         # Home page with features & pricing
│   ├── create_account.html # Account creation form
│   ├── success.html      # Success confirmation page
│   ├── dashboard.html    # Admin dashboard
│   └── request_detail.html # Request details page
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

## Pages

### Home Page (`/`)
- Hero section with CTA
- Features showcase (6 features)
- Pricing table (3 plans)
- Call-to-action section
- Responsive grid layout

### Create Account (`/create-account/`)
- Comprehensive form for account setup
- Platform selection (TikTok, YouTube, Both)
- Niche and content description fields
- Optional social media links
- Form validation with error messages

### Success Page (`/success/<id>/`)
- Confirmation with request details
- Reference number
- Timeline of next steps
- Contact information

### Dashboard (`/dashboard/`)
- Overview statistics
- Table of all requests
- Status tracking
- Quick view links

### Request Detail (`/request/<id>/`)
- Full request information
- Timeline tracking
- All details displayed
- Back navigation

## Admin Interface
Access at `/admin/` after logging in with superuser credentials.

Features:
- View all account requests
- Filter by platform, status, experience level, date
- Search by name, email, username, niche
- Edit request status and details
- Export capabilities

## Customization

### Colors
Edit the color values in `templates/base.html`:
```javascript
tailwind.config = {
    theme: {
        extend: {
            colors: {
                'space-gray': '#1a1a1a',
                'dark-green': '#1B5E20',
                'light-green': '#2E7D32',
            }
        }
    }
}
```

### Dark Mode
Dark mode toggle is built-in. Uses localStorage to save preference.
- Uses `class="dark"` on html element
- Apply with `dark:` prefix in Tailwind classes

### Forms
Form styling is in `apps/accounts/forms.py`. All inputs have consistent styling with focus states.

## Database Model

**AccountRequest**
- full_name (CharField)
- email (EmailField)
- phone (CharField)
- platform (CharField - choice field)
- preferred_username (CharField)
- niche (CharField)
- description (TextField)
- website (URLField, optional)
- instagram (CharField, optional)
- experience (CharField - choice field)
- status (CharField - choice field: pending, in_progress, completed)
- created_at (DateTimeField)
- updated_at (DateTimeField)

## Development

### Adding a New Page
1. Create a view in `apps/accounts/views.py`
2. Create a template in `templates/`
3. Add URL route in `apps/accounts/urls.py`
4. Extend `base.html` for consistency

### Modifying Forms
Edit `apps/accounts/forms.py` to add/remove fields. All fields automatically get Tailwind styling.

### Updating Styling
Since Tailwind is via CDN, use Tailwind classes directly in HTML templates. Custom colors are defined in `base.html`.

## Deployment

### Using Gunicorn (Production)
```bash
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Environment Variables
Create a `.env` file:
```
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

Use `python-decouple` to load these in `settings.py`.

### Database
For production, consider using PostgreSQL:
```bash
pip install psycopg2-binary
```

Update `DATABASES` in `settings.py`.

## Support
For issues or questions, contact support@creatorsuite.com

## License
MIT License
