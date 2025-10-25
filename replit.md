# Sensory Profile Assessment Application

## Project Overview
A Django web application for conducting sensory profile assessments for children. The application allows users to register, log in, submit sensory profile questionnaires, and view their submission history. Administrators can view all submissions through the Django admin panel.

## Features
- User authentication (registration, login, logout) using Django's built-in auth system
- Sensory profile questionnaire with 7 categories:
  - Auditory Processing
  - Visual Processing  
  - Touch/Tactile Processing
  - Movement/Vestibular Processing
  - Body Position/Proprioception
  - Oral Sensory Processing
  - Conduct/Behavioral Responses
- Each category contains 5 questions rated on a 4-point scale
- User dashboard showing personal submission history
- Individual submission viewing with responses organized by category
- Django admin panel with full access to all submissions for administrators

## Technical Stack
- **Backend**: Django 5.2.7
- **Database**: SQLite (Django default)
- **Frontend**: Bootstrap 5.3.0
- **Python**: 3.11

## Project Structure
```
sensory_profile_project/
├── assessments/          # Main Django app
│   ├── models.py        # Database models
│   ├── views.py         # View functions
│   ├── forms.py         # Form definitions and questions
│   ├── admin.py         # Admin panel configuration
│   └── urls.py          # URL routing
├── templates/           # HTML templates
│   └── assessments/
│       ├── base.html
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       ├── new_submission.html
│       └── view_submission.html
└── sensory_profile_project/  # Django project settings
    ├── settings.py
    └── urls.py
```

## Database Models
- **SensoryProfileSubmission**: Stores child information and links to user
- **SensoryResponse**: Stores individual question responses with category and rating

## Access Control
- Users can only view their own submissions
- Admin users have full access to all submissions via Django admin panel
- Unauthorized access attempts return 404 errors

## Development Server
The application runs on port 5000:
```bash
python manage.py runserver 0.0.0.0:5000
```

## Admin Panel
Access the admin panel at `/admin/` to view all submissions and manage users.

## Recent Changes
- 2025-10-25: Initial project setup with complete functionality
- Fixed template issues with radio button rendering
- Implemented proper access control with get_object_or_404
