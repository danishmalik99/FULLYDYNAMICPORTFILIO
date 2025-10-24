# Django Portfolio Website

## Overview
A production-ready, minimal-clean 2-page portfolio website built with Django, vanilla JavaScript, and styled with Bootstrap + Tailwind CSS via CDN.

## Purpose
Professional portfolio website to showcase projects, skills, experience, and achievements. Features a modern design with alternating black/white sections, smooth animations, and fully database-driven content.

## Current State
✅ **Fully functional and ready to use**

The website includes:
- **Home Page**: Hero section, About, Skills & Education, Experience cards, Goals & Achievements, Contact form
- **Projects Page**: Responsive grid with VIP-style cards, load-more pagination
- **Admin Panel**: Full Django admin for managing all content
- **Contact System**: AJAX form with email notifications and toast messages

## Recent Changes (October 24, 2025)
- Initial project setup with Django 5.2.7
- Created all database models (Profile, Skill, Education, Experience, Achievement, Goal, Project, ContactMessage)
- Implemented all views with proper queryset optimization
- Built responsive templates with alternating white/black sections
- Added custom CSS for animations and transitions
- Implemented vanilla JavaScript features (navbar scroll, animations, AJAX contact form, load-more)
- Created admin panel with filters and search
- Seeded demo data with placeholders for easy customization

## Project Architecture

### Technology Stack
- **Backend**: Django 5.2.7, Python 3.11
- **Database**: SQLite3 (development), can be swapped for PostgreSQL in production
- **Frontend**: HTML, CSS, Bootstrap 5, Tailwind CSS (CDN), Vanilla JavaScript
- **Fonts**: Google Fonts (Inter for body, Playfair Display for headings)
- **Icons**: Font Awesome 6

### Directory Structure
```
portfolio_site/
├── manage.py                    # Django management script
├── portfolio_site/              # Project settings
│   ├── settings.py             # Configuration
│   ├── urls.py                 # URL routing
│   └── wsgi.py                 # WSGI config
├── core/                        # Main app
│   ├── models.py               # Database models
│   ├── views.py                # View logic
│   ├── admin.py                # Admin configuration
│   ├── templates/core/         # Templates
│   │   ├── base.html           # Base template
│   │   ├── home.html           # Home page
│   │   └── projects.html       # Projects page
│   ├── static/core/            # Static files
│   │   ├── css/custom.css      # Custom styles
│   │   └── js/main.js          # JavaScript
│   └── templatetags/           # Custom template filters
│       └── core_filters.py     # Split filter
├── media/                       # User uploads (images, CV)
└── seed_data.py                # Demo data seeder
```

### Key Features
1. **Database-Driven Content**: All content managed through Django admin
2. **Responsive Design**: Mobile-first approach, works on all screen sizes
3. **Modern UI**: Smooth animations, hover effects, gradient backgrounds
4. **AJAX Contact Form**: No page reload, toast notifications
5. **Load-More Pagination**: Projects page with infinite scroll functionality
6. **Alternating Sections**: White/black sections for visual interest
7. **SEO-Friendly**: Semantic HTML, proper meta tags

### API Endpoints
- `GET /` - Home page
- `GET /projects/` - Projects page
- `GET /api/projects/?page=N` - Projects JSON API for pagination
- `POST /api/contact/` - Contact form submission
- `GET /admin/` - Django admin panel

## User Preferences
- Prefers clean, minimal design
- Wants easily replaceable placeholders (YOUR_NAME, YOUR_TITLE, etc.)
- No React/Vue/jQuery - vanilla JavaScript only
- CDN-only approach for Tailwind and Bootstrap
- Professional, modern aesthetic

## Getting Started

### Admin Access
- URL: http://localhost:5000/admin/
- Username: `admin`
- Password: `admin123`

### Customizing Content
1. Log into admin panel
2. Update Profile with your information
3. Add/edit Skills, Education, Experience
4. Add your Projects with images, GitHub/Live URLs
5. Set your Goals and Achievements
6. Replace placeholder data created by seed_data.py

### Running the Project
The workflow is already configured to run:
```bash
python manage.py runserver 0.0.0.0:5000
```

### Email Configuration
Currently using console backend for development. To enable real email:
1. Update `portfolio_site/settings.py`:
   ```python
   EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
   EMAIL_HOST = 'smtp.gmail.com'  # Your SMTP host
   EMAIL_PORT = 587
   EMAIL_USE_TLS = True
   EMAIL_HOST_USER = 'your-email@example.com'
   EMAIL_HOST_PASSWORD = 'your-password'
   CONTACT_RECIPIENT_EMAIL = 'your-email@example.com'
   ```

## Database Models

### Profile
Personal information, bio, profile image, social links, CV file

### Skill
Skills with proficiency levels (0-100) and categories

### Education
Educational background with school, degree, years, details

### Experience
Work experience with role, company, dates, summary, company logo

### Achievement
Metrics and accomplishments (e.g., "15+ Projects")

### Goal
Personal and professional goals

### Project
Portfolio projects with title, description, tech stack, images, GitHub/Live URLs

### ContactMessage
Messages submitted through contact form

## Deployment Notes
- Change `DEBUG = False` in settings.py for production
- Configure proper SECRET_KEY
- Set up PostgreSQL or MySQL for production database
- Use `python manage.py collectstatic` to collect static files
- Configure proper ALLOWED_HOSTS
- Set up Gunicorn or uWSGI for WSGI server
- Consider using WhiteNoise for static file serving

## Next Steps
1. Replace all placeholder content with your real information
2. Upload your profile image and project screenshots
3. Upload your CV file
4. Customize colors if desired (currently white/black alternating)
5. Test contact form with real email configuration
6. Deploy to production (Heroku, DigitalOcean, AWS, etc.)
