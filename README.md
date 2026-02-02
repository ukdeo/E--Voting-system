# E-Voting System - Django Web Application

A complete, professional e-voting system built with Django, featuring modern UI/UX, secure authentication, and comprehensive election management.

## 🎯 Features

### For Voters
- **User Registration & Authentication** - Secure signup and login system
- **Cast Votes** - Easy-to-use ballot interface with candidate photos
- **View Results** - Real-time election results with visual charts
- **Responsive Design** - Works perfectly on desktop, tablet, and mobile

### For Administrators
- **Admin Dashboard** - Comprehensive overview with statistics
- **Manage Positions** - Create and configure electoral positions
- **Manage Candidates** - Add candidates with photos and bios
- **Manage Voters** - View all registered voters and voting status
- **Control Voting** - Open/close voting periods
- **Reset Votes** - Clear all voting data when needed

### Security Features
- ✅ User authentication required
- ✅ One person, one vote enforcement
- ✅ CSRF protection on all forms
- ✅ Admin-only access to management features
- ✅ Secure password requirements

## 📋 System Requirements

- Python 3.8 or higher
- pip (Python package installer)
- SQLite (included with Python)

## 🚀 Installation

### 1. Extract the Project
```bash
cd evoting_system
```

### 2. Create Virtual Environment (Recommended)
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 6. Create Election Settings
```bash
python manage.py shell
```
Then in the Python shell:
```python
from voting.models import ElectionSettings
ElectionSettings.objects.create(
    election_title="Student Council Election 2024",
    election_active=True
)
exit()
```

### 7. Run the Development Server
```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

## 📖 Usage Guide

### Initial Setup

1. **Login as Admin**
   - Go to `http://127.0.0.1:8000/admin/dashboard/`
   - Login with your superuser credentials

2. **Add Positions**
   - Click "Manage Positions"
   - Add positions (e.g., President, Vice President)
   - Set maximum votes per position
   - Set priority (display order)

3. **Add Candidates**
   - Click "Manage Candidates"
   - Add candidates for each position
   - Upload photos (optional)
   - Write candidate bios

4. **Control Voting**
   - Use "Open Voting" / "Close Voting" button
   - Voting must be open for voters to cast ballots

### For Voters

1. **Register**
   - Click "Register" on homepage
   - Fill in required information
   - Create account

2. **Login**
   - Use your username and password
   - Access voter dashboard

3. **Cast Vote**
   - Click "Cast Your Vote"
   - Select candidates (follow max vote rules)
   - Submit ballot

4. **View Results**
   - Click "View Results" from dashboard
   - See live vote tallies and winners

## 🎨 Application Structure

```
evoting_system/
├── evoting/                 # Project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── voting/                  # Main application
│   ├── models.py           # Database models
│   ├── views.py            # View logic
│   ├── forms.py            # Form definitions
│   ├── admin.py            # Admin interface
│   ├── urls.py             # App URLs
│   ├── templates/          # HTML templates
│   │   └── voting/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── voter_dashboard.html
│   │       ├── cast_vote.html
│   │       ├── results.html
│   │       ├── admin_dashboard.html
│   │       ├── manage_positions.html
│   │       ├── manage_candidates.html
│   │       └── manage_voters.html
│   └── static/             # CSS, JS, images
├── media/                   # Uploaded files
├── manage.py               # Django management script
└── requirements.txt        # Python dependencies
```

## 🗄️ Database Models

### Position
- Name
- Maximum votes allowed
- Priority (display order)

### Candidate
- Full name
- Position (foreign key)
- Biography
- Photo

### Voter
- User (one-to-one with Django User)
- Phone number
- Has voted flag
- Voted at timestamp

### Vote
- Voter (foreign key)
- Position (foreign key)
- Candidate (foreign key)

### ElectionSettings
- Election title
- Election active status
- Allow revote option
- Show results before end option

## 🎨 Design Features

### Modern UI/UX
- **Gradient Color Scheme** - Beautiful purple/pink/blue gradients
- **Responsive Layout** - Bootstrap 5 framework
- **Card-Based Design** - Clean, modern card interfaces
- **Smooth Animations** - Hover effects and transitions
- **Icon Integration** - Font Awesome icons throughout

### User Experience
- **Clear Navigation** - Intuitive menu structure
- **Alert Messages** - Success/error feedback
- **Form Validation** - Client and server-side validation
- **Loading States** - Visual feedback for actions
- **Confirmation Dialogs** - Prevent accidental actions

## 🔧 Admin Panel

Access Django admin at: `http://127.0.0.1:8000/admin/`

Features:
- Full CRUD operations for all models
- Inline editing
- Search and filters
- Bulk actions

## 📱 URLs Reference

### Public URLs
- `/` - Homepage
- `/register/` - Voter registration
- `/login/` - User login
- `/logout/` - User logout

### Voter URLs
- `/dashboard/` - Voter dashboard
- `/vote/` - Cast vote page
- `/results/` - View results

### Admin URLs
- `/admin/dashboard/` - Admin dashboard
- `/admin/positions/` - Manage positions
- `/admin/candidates/` - Manage candidates
- `/admin/voters/` - Manage voters
- `/admin/toggle-voting/` - Open/close voting
- `/admin/reset-votes/` - Reset all votes

## 🛡️ Security Considerations

### For Production Deployment

1. **Change SECRET_KEY**
   ```python
   # In settings.py
   SECRET_KEY = 'your-secure-random-key-here'
   ```

2. **Set DEBUG to False**
   ```python
   DEBUG = False
   ```

3. **Configure ALLOWED_HOSTS**
   ```python
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
   ```

4. **Use PostgreSQL or MySQL**
   - SQLite is fine for development
   - Use proper database for production

5. **Set up HTTPS**
   - Use SSL certificate
   - Configure secure cookies

6. **Configure Email**
   - For password resets
   - For notifications

## 🎯 Customization

### Change Color Scheme
Edit `base.html` CSS variables:
```css
:root {
    --primary-gradient: linear-gradient(135deg, #your-color-1, #your-color-2);
}
```

### Modify Election Title
Update in Django admin or shell:
```python
settings = ElectionSettings.get_settings()
settings.election_title = "Your Election Name"
settings.save()
```

### Add Custom Fields
Edit `models.py` and run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

## 📊 Features Checklist

- ✅ User registration and authentication
- ✅ Voter dashboard
- ✅ Ballot casting interface
- ✅ Real-time results display
- ✅ Admin dashboard with statistics
- ✅ Position management
- ✅ Candidate management (with photos)
- ✅ Voter management
- ✅ Voting control (open/close)
- ✅ Vote reset functionality
- ✅ Responsive design
- ✅ Modern UI/UX
- ✅ Security features
- ✅ CSRF protection
- ✅ Form validation
- ✅ Error handling

## 🐛 Troubleshooting

### Database Errors
```bash
python manage.py flush  # Clear database
python manage.py migrate  # Re-run migrations
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Port Already in Use
```bash
python manage.py runserver 8080  # Use different port
```

### Migration Issues
```bash
python manage.py makemigrations voting --empty
python manage.py migrate
```

## 📝 Sample Data

To add sample data for testing:

```bash
python manage.py shell
```

```python
from voting.models import Position, Candidate, ElectionSettings
from django.contrib.auth.models import User

# Create positions
Position.objects.create(name="President", max_vote=1, priority=1)
Position.objects.create(name="Vice President", max_vote=1, priority=2)
Position.objects.create(name="Secretary", max_vote=1, priority=3)

# Create candidates
president_pos = Position.objects.get(name="President")
Candidate.objects.create(
    position=president_pos,
    fullname="John Doe",
    bio="Experienced leader with vision for change"
)
```

## 🔄 Workflow

1. **Admin Setup** → Create positions and add candidates
2. **Voter Registration** → Users register for voting
3. **Open Voting** → Admin opens voting period
4. **Voters Cast Ballots** → Registered voters select candidates
5. **View Results** → Real-time results available
6. **Close Voting** → Admin closes voting period
7. **Final Results** → Winners announced

## 📄 License

This project is provided as-is for educational and organizational use.

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django documentation
3. Check model and view logic
4. Verify database migrations

## 🎓 Technologies Used

- **Backend**: Django 4.2
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Database**: SQLite (development) / PostgreSQL (production recommended)
- **Icons**: Font Awesome 6
- **Image Processing**: Pillow

---

**Version**: 1.0
**Created**: 2024
**Framework**: Django 4.2+
**License**: Open Source

Enjoy your professional e-voting system! 🗳️
