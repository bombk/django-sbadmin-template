# Django SB Admin 2 Dashboard

A complete Django project integrating the popular SB Admin 2 Bootstrap dashboard template. This project provides a fully functional admin dashboard with modern UI components, charts, tables, and authentication pages.

## Features

- **Modern Dashboard Interface**: Clean and responsive SB Admin 2 design
- **Django Models**: Pre-built models for dashboard stats, chart data, and user profiles
- **Admin Interface**: Fully configured Django admin with custom model admin classes
- **Multiple Pages**: Dashboard, charts, tables, utilities, and authentication pages
- **Sample Data**: Pre-populated with sample dashboard statistics and table data
- **Responsive Design**: Mobile-friendly Bootstrap 4 layout
- **Static Files Management**: Properly configured static files serving

## Project Structure

```
sbadmin_django_project/
├── dashboard/                  # Main Django app
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── urls.py                # URL patterns
│   ├── admin.py               # Admin configuration
│   └── migrations/            # Database migrations
├── sbadmin_django_project/    # Project settings
│   ├── settings.py            # Django settings
│   ├── urls.py                # Main URL configuration
│   └── wsgi.py                # WSGI configuration
├── staticfiles/               # Collected static files
└── manage.py                  # Django management script
```

## Models

### UserProfile
- Extends Django's User model with additional fields
- Fields: avatar, phone, address, timestamps

### DashboardStats
- Stores dashboard statistics cards
- Fields: title, value, icon, color, timestamps

### ChartData
- Stores chart configuration and data
- Fields: chart_type, label, data (JSON), timestamps

### TableData
- Sample employee data for tables
- Fields: name, position, office, age, start_date, salary

## Available Pages

- **Dashboard** (`/`) - Main dashboard with stats cards and charts
- **Charts** (`/charts/`) - Various chart examples
- **Tables** (`/tables/`) - DataTables with sample employee data
- **Buttons** (`/buttons/`) - Button components showcase
- **Cards** (`/cards/`) - Card components examples
- **Utilities** - Color, border, animation, and other utility pages
- **Authentication** - Login, register, forgot password, and 404 pages

## Installation & Setup

1. **Clone or download the project**
2. **Install Django**:
   ```bash
   pip install Django
   ```

3. **Navigate to project directory**:
   ```bash
   cd sbadmin_django_project
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files**:
   ```bash
   python manage.py collectstatic
   ```

7. **Run development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the dashboard**:
   - Main dashboard: http://localhost:8000/
   - Admin interface: http://localhost:8000/admin/

## Configuration

### Settings Configuration
The project is configured with:
- **INSTALLED_APPS**: Includes the dashboard app
- **TEMPLATES**: Configured to use SB Admin 2 templates
- **STATICFILES_DIRS**: Points to SB Admin 2 static files
- **STATIC_ROOT**: Set for production static file serving

### URL Configuration
- Main project URLs include dashboard app URLs
- Dashboard app provides all page routes
- Static files serving configured for development

## Customization

### Adding New Dashboard Stats
```python
# In views.py, modify the stats list in dashboard view
stats = [
    {'title': 'Your Metric', 'value': '$50,000', 'icon': 'fas fa-chart-line', 'color': 'success'},
    # Add more stats...
]
```

### Adding Chart Data
```python
# In views.py, modify chart_data in charts view
chart_data = {
    'your_chart': {
        'labels': ['Label1', 'Label2', 'Label3'],
        'data': [100, 200, 300]
    }
}
```

### Database Models
All models are registered in the Django admin interface for easy data management.

## Production Deployment

1. **Set DEBUG = False** in settings.py
2. **Configure ALLOWED_HOSTS** with your domain
3. **Set up proper database** (PostgreSQL, MySQL, etc.)
4. **Configure static files serving** with a web server
5. **Set up HTTPS** and security headers

## Dependencies

- **Django 5.2.5+**: Web framework
- **Bootstrap 4.6.0**: CSS framework (included in SB Admin 2)
- **Font Awesome 5**: Icons (included in SB Admin 2)
- **Chart.js**: Charts functionality (included in SB Admin 2)
- **DataTables**: Table functionality (included in SB Admin 2)

## License

This project integrates SB Admin 2, which is released under the MIT License. The Django integration code is also available under the MIT License.

## Support

For Django-specific issues, refer to the Django documentation. For SB Admin 2 template issues, visit the Start Bootstrap website or GitHub repository.

