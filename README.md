# py-sql-crud-app

## Overview
A complete CRUD (Create, Read, Update, Delete) web application for managing users. Built with Flask, featuring a responsive web UI.

## Features
✅ Create, Read, Update, Delete users  
✅ Modern web interface  
✅ Responsive design (desktop & mobile)  
✅ Clean architecture (models, services, repositories)  

## Project Structure
```
py_sql_crud/
├── Procfile                     # Production startup
├── README.md                    # This file
├── requirements.txt             # Python packages
├── runtime.txt                  # Python version
│
├── src/                         # Application source code
│   ├── __init__.py
│   ├── config.py                # App configuration
│   ├── db.py                    # Database connection
│   ├── main.py                  # Application entry point
│   │
│   ├── cli/                     # Command line interface
│   │   ├── __init__.py
│   │   ├── menu.py
│   │   └── more_menu.py
│   │
│   ├── migrations/              # Database schema & seed data
│   │   ├── schema.sql
│   │   └── seed.sql
│   │
│   ├── models/                  # Database models
│   │   ├── __init__.py
│   │   └── user.py
│   │
│   ├── repositories/            # Data access layer
│   │   ├── __init__.py
│   │   └── user_repository.py
│   │
│   ├── services/                # Business logic layer
│   │   ├── __init__.py
│   │   └── user_service.py
│   │
│   ├── static/                  # Static assets
│   │   └── style.css
│   │
│   └── templates/               # HTML templates
│       ├── base.html
│       ├── create.html
│       ├── edit.html
│       ├── index.html
│       └── view.html
│
└── tests/                       # Unit tests
    ├── __init__.py
    └── test_user_crud.py
```

## Installation & Setup

### 1. Prerequisites
- Python 3.11+
- pip

### 2. Clone Repository
```bash
git clone <repository-url>
cd py-sql-crud-app
```

### 3. Create Virtual Environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Initialize Database
```bash
python -c "import sqlite3; db = sqlite3.connect('app.db'); db.executescript(open('src/migrations/schema.sql').read()); db.executescript(open('src/migrations/seed.sql').read()); db.close()"
```

### 6. Run Application
```bash
python src/main.py
```
Open: **http://localhost:5000**

## Usage

**Create User:** Click "+ New User" → Fill form → Submit  
**View Users:** Home page shows all users in table  
**View Details:** Click "View" button  
**Edit User:** Click "Edit" → Update → Submit  
**Delete User:** Click "Delete" → Confirm  

## Running Tests
```bash
python -m pytest tests/
```

## Deploy Online (Railway)

### Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "CRUD app with Flask UI"
git remote add origin <your-github-url>
git push -u origin main
```

### Step 2: Deploy to Railway
1. Go to https://railway.app
2. Sign in with GitHub
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Choose your repository
6. Click "Deploy Now"

### Step 3: Set Environment Variables
In Railway dashboard, go to "Variables":
- Add: `FLASK_ENV=production`
- Add: `SECRET_KEY=your-random-secret-key`
- Save

### Step 4: Get Live URL
Railway provides your app URL (e.g., `https://yourapp-prod.up.railway.app`)

### Step 5: Auto-Deploy
Every `git push` automatically redeploys

## Technology Stack
- **Framework:** Flask
- **Server:** Gunicorn
- **Frontend:** HTML5, CSS3
- **Database:** SQLite

## Troubleshooting

**Port 5000 already in use?**  
Edit `src/main.py` and change port to 5001

**Import errors?**  
Run: `pip install -r requirements.txt`

**Deployment fails?**  
Check Railway logs in dashboard

## License
MIT License