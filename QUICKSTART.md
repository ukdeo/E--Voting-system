# QUICK START GUIDE - E-Voting System

## Get Started in 5 Minutes! ⚡

### Step 1: Install Dependencies
```bash
cd evoting_system
pip install -r requirements.txt
```

### Step 2: Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Admin Account
```bash
python manage.py createsuperuser
```
Enter: username, email, password

### Step 4: Create Election Settings
```bash
python manage.py shell
```
Copy and paste:
```python
from voting.models import ElectionSettings
ElectionSettings.objects.create(election_title="My Election 2024", election_active=True)
exit()
```

### Step 5: Run Server
```bash
python manage.py runserver
```

### Step 6: Access the Application

**Homepage**: http://127.0.0.1:8000/

**Admin Dashboard**: http://127.0.0.1:8000/admin/dashboard/

**Django Admin**: http://127.0.0.1:8000/admin/

## First Time Setup Checklist

After running the server, login as admin and:

1. ✅ Go to Admin Dashboard
2. ✅ Add Positions (e.g., President, Vice President)
3. ✅ Add Candidates for each position
4. ✅ Make sure "Voting is Open"
5. ✅ Register as a voter (use different browser or incognito)
6. ✅ Cast a test vote
7. ✅ View results

## Default Login

**Admin**: The username/password you created in Step 3

**Voters**: Register new accounts via the registration page

## Common Commands

```bash
# Start server
python manage.py runserver

# Create new admin
python manage.py createsuperuser

# Reset database
python manage.py flush

# Make migrations
python manage.py makemigrations
python manage.py migrate

# Collect static files
python manage.py collectstatic
```

## Need Help?

Check the full README.md for:
- Detailed documentation
- Troubleshooting guide
- Customization options
- Security considerations

## Features Overview

### 👥 For Voters
- Register and login
- Cast votes easily
- View real-time results

### 🛠️ For Admins
- Manage positions
- Manage candidates
- Control voting status
- View statistics

Ready to get started? Run the commands above! 🚀
