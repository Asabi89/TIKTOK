# Quick Reference - All URLs and Services

## Public User Routes (Accessible to Everyone)

### Home Page
- **URL**: `/`
- **View**: `home()`
- **Template**: `home.html`
- **Description**: Home page with service overview

### TikTok/YouTube Account Creation
- **Form URL**: `/create-account/`
- **View**: `create_account()`
- **Form Class**: `AccountRequestForm`
- **Template**: `create_account.html`
- **Success URL**: `/success/account/<id>/`
- **Success View**: `account_success()`
- **Success Template**: `success.html`

### PayPal Account Creation
- **Form URL**: `/create-paypal/`
- **View**: `create_paypal()`
- **Form Class**: `PayPalRequestForm`
- **Template**: `create_paypal.html`
- **Success URL**: `/success/paypal/<id>/`
- **Success View**: `paypal_success()`
- **Success Template**: `success.html`

### Perfect Money Crypto
- **Form URL**: `/create-perfectmoney/`
- **View**: `create_perfectmoney()`
- **Form Class**: `PerfectMoneyRequestForm`
- **Template**: `create_perfectmoney.html`
- **Success URL**: `/success/perfectmoney/<id>/`
- **Success View**: `perfectmoney_success()`
- **Success Template**: `success.html`

---

## Admin-Only Routes (Requires Staff/Admin Login)

### Dashboard
- **URL**: `/dashboard/`
- **View**: `dashboard()` - **Auth check included**
- **Template**: `dashboard.html`
- **Description**: View all requests from all services
- **Access**: Requires `request.user.is_staff == True`
- **Shows**: Account, PayPal, and Perfect Money requests

### Request Details
- **URL**: `/request/<id>/`
- **View**: `request_detail()` - **Auth check included**
- **Template**: `request_detail.html`
- **Description**: View detailed info for a specific request
- **Access**: Requires `request.user.is_staff == True`
- **Query Param**: `service=account|paypal|perfectmoney`

### Django Admin Interface
- **URL**: `/admin/`
- **Models Registered**:
  - `AccountRequest` - TikTok/YouTube
  - `PayPalRequest` - PayPal accounts
  - `PerfectMoneyRequest` - Crypto services
- **Features**: Filter, search, edit, delete

---

## Database Models

### AccountRequest
```python
full_name, email, phone
platform (TikTok/YouTube/Both)
preferred_username, niche, description
website, instagram
experience (Beginner/Intermediate/Advanced)
status (Pending/In Progress/Completed)
created_at, updated_at
```

### PayPalRequest
```python
full_name, email, phone
account_type (Personal/Business)
business_name
country, currency
description
website
status (Pending/In Progress/Completed)
created_at, updated_at
```

### PerfectMoneyRequest
```python
full_name, email, phone
service_type (Create/Buy/Sell/Exchange)
amount (Decimal)
crypto_type (Bitcoin/Ethereum/USDT/Other)
wallet_address
description
preferred_payment (Bank/Card/Crypto/Other)
status (Pending/In Progress/Completed)
created_at, updated_at
```

---

## Form Classes

### AccountRequestForm
```python
from accounts.forms import AccountRequestForm
# Fields: full_name, email, phone, platform, preferred_username, niche, description, website, instagram, experience
```

### PayPalRequestForm
```python
from accounts.forms import PayPalRequestForm
# Fields: full_name, email, phone, account_type, business_name, country, currency, description, website
```

### PerfectMoneyRequestForm
```python
from accounts.forms import PerfectMoneyRequestForm
# Fields: full_name, email, phone, service_type, amount, crypto_type, wallet_address, description, preferred_payment
```

---

## WhatsApp Integration

All services send WhatsApp messages with:
- Service name and emoji
- All form details
- **Reference number** (#ID) for tracking
- Gratitude message

**WhatsApp Number**: Configured in `.env` file
```
WHATSAPP_NUMBER=+22990239787
```

**Message Flow**:
1. User submits form
2. Data saved to database (regardless of WhatsApp)
3. Message generated with all details
4. URL encoded for WhatsApp Web
5. User redirected to WhatsApp with pre-filled message
6. User clicks "Send" to complete
7. Reference number visible on success page

---

## Admin Dashboard

The `/dashboard/` shows:
- **Total Requests**: Count of all submissions across all services
- **Account Requests**: TikTok/YouTube submissions
- **PayPal Requests**: PayPal account requests
- **Perfect Money Requests**: Crypto service requests

**Admin Authentication**:
```python
if not request.user.is_staff:
    messages.error(request, 'Access denied. Admin only.')
    return redirect('home')
```

---

## Configuration Files

### .env (Environment Variables)
```
SECRET_KEY=your-secret-key
DEBUG=True  # Set to False in production
ALLOWED_HOSTS=localhost,127.0.0.1
WHATSAPP_NUMBER=+22990239787
```

### settings.py
- Uses `python-decouple` to load environment variables
- All sensitive data from `.env`
- Database: SQLite (db.sqlite3)

---

## Common Tasks

### Adding a New Field to a Service
1. Update the Model in `accounts/models.py`
2. Update the Form in `accounts/forms.py`
3. Update the WhatsApp message function in `accounts/views.py`
4. Run migrations: `python manage.py makemigrations && python manage.py migrate`
5. Update admin fieldsets in `accounts/admin.py`
6. Update template in `templates/create_*.html`

### Viewing All Requests
1. Go to `/admin/`
2. Login with superuser credentials
3. Select service model (AccountRequest, PayPalRequest, etc.)
4. View, filter, search, or edit

### Changing WhatsApp Number
1. Edit `.env` file
2. Update `WHATSAPP_NUMBER=+your_number`
3. Restart Django server

### Access Control
- **Public**: Home, all form pages, success pages
- **Admin Only**: Dashboard, request detail, admin interface
- **No Auth Required**: Home page and service forms (intentional for open signup)

---

## Environment Setup

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your values

# Run migrations (already done)
python manage.py migrate

# Create superuser for admin
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

---

## Files Changed/Created

### New Files
- `templates/create_paypal.html`
- `templates/create_perfectmoney.html`
- `accounts/migrations/0002_paypalrequest_perfectmoneyrequest.py`
- `SERVICES_UPDATE.md` (this documentation)
- `.env.example`
- `.env`

### Modified Files
- `accounts/models.py` - Added 2 new models
- `accounts/forms.py` - Added 2 new forms
- `accounts/views.py` - Completely rewritten with new services
- `accounts/urls.py` - Added 6 new routes
- `accounts/admin.py` - Registered new models
- `config/settings.py` - Environment variables configuration

---

## Migration History

```bash
# Applied migrations
accounts/migrations/0001_initial.py (auto-created)
accounts/migrations/0002_paypalrequest_perfectmoneyrequest.py (new models)
```

---

## Testing Checklist

- [ ] Can submit TikTok/YouTube form
- [ ] Can submit PayPal form
- [ ] Can submit Perfect Money form
- [ ] Each redirects to WhatsApp correctly
- [ ] Data saved to database for each
- [ ] Success pages show correct service name
- [ ] Admin dashboard accessible with login
- [ ] Admin dashboard blocked without login
- [ ] All models visible in `/admin/`
- [ ] Can filter/search in admin
- [ ] Can edit status in admin
- [ ] WhatsApp messages are formatted correctly
- [ ] Reference numbers work on success pages

---

## Troubleshooting

### 404 on new routes
- Run `python manage.py runserver` to reload
- Check URL patterns in `accounts/urls.py`
- Make sure app is in `INSTALLED_APPS`

### Forms not showing
- Check template exists
- Verify form class imported in views
- Run `python manage.py runserver` to reload

### Database errors
- Run `python manage.py migrate`
- Check for missing fields
- Review migration file

### WhatsApp not redirecting
- Verify `WHATSAPP_NUMBER` in `.env`
- Check URL encoding
- Test with WhatsApp Web open

---

## Support

For issues or questions, refer to:
- `README.md` - Project overview
- `SETUP.md` - Installation guide
- `SERVICES_UPDATE.md` - Service details
- `IMPLEMENTATION_SUMMARY.md` - Previous features
- `.env.example` - Configuration reference
