# Quick Start Guide

## Windows Quick Setup (5 minutes)

### Step 1: Install Dependencies
```bash
# Install Python packages
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Setup PostgreSQL Database

**If PostgreSQL is not installed:**
1. Download from: https://www.postgresql.org/download/windows/
2. Install with default settings
3. Remember the password for `postgres` user

**Create the database:**
```bash
# Open Command Prompt or PowerShell
psql -U postgres

# In psql terminal, enter your postgres password
CREATE DATABASE expense_tracker;
\q
```

### Step 3: Update .env (if needed)
Edit `backend\.env` - the default should work if PostgreSQL password is `password`

### Step 4: Start Backend
```bash
cd backend
venv\Scripts\activate
python main.py
```
✅ Backend is running at `http://localhost:8000`

### Step 5: Start Frontend
```bash
# Open another terminal/command prompt
cd frontend
python -m http.server 8080
```
✅ Open `http://localhost:8080` in your browser

### Step 6: Test the App
1. Click "Register"
2. Create a test account
3. Add an expense
4. Done!

## Troubleshooting

### PostgreSQL Connection Failed
- Check if PostgreSQL service is running (Task Manager > Services)
- Verify password in .env matches your PostgreSQL installation
- Try: `psql -U postgres -h localhost`

### Port 8000 Already in Use
```bash
# Use a different port
python -m uvicorn main:app --port 8001 --reload
# Update API_URL in index.html to http://localhost:8001
```

### Port 8080 Already in Use
```bash
cd frontend
python -m http.server 8081
# Open http://localhost:8081
```

## API Documentation

After starting the backend, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Default Test Credentials

After registering, use the credentials you created. Example:
- Username: `testuser`
- Password: `testpass123`
