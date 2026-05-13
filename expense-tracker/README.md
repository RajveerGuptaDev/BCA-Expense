# Expense Tracker App

A full-stack expense tracking application built with FastAPI, PostgreSQL, SQLAlchemy, and vanilla JavaScript.

## Features

✅ User Authentication (JWT-based)
✅ Create, Read, Update, Delete Expenses
✅ Expense Categories (Food, Transport, Entertainment, Shopping, Bills, Health, Education, Other)
✅ Expense Statistics (Total expenses, Count, By category)
✅ Responsive UI with modern design
✅ Secure password hashing with bcrypt
✅ CORS enabled for frontend-backend communication

## Tech Stack

**Backend:**
- FastAPI
- SQLAlchemy ORM
- PostgreSQL
- JWT Authentication
- Bcrypt for password hashing

**Frontend:**
- HTML5
- CSS3 (Responsive Design)
- Vanilla JavaScript (ES6+)
- Fetch API for HTTP requests

## Project Structure

```
expense-tracker/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── database.py          # SQLAlchemy setup
│   ├── models.py            # Database models (User, Expense)
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # JWT authentication
│   ├── crud.py              # Database operations
│   ├── requirements.txt     # Python dependencies
│   └── .env                 # Environment variables
└── frontend/
    └── index.html           # Single page application
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- PostgreSQL 12+
- Git

### Backend Setup

1. **Install PostgreSQL** (if not already installed)
   - Windows: Download from https://www.postgresql.org/download/windows/
   - During installation, remember the password you set for the `postgres` user

2. **Create Database**
   ```bash
   # Connect to PostgreSQL
   psql -U postgres
   
   # In psql terminal
   CREATE DATABASE expense_tracker;
   \q
   ```

3. **Navigate to backend directory**
   ```bash
   cd backend
   ```

4. **Create virtual environment**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

5. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

6. **Configure .env file**
   - Edit `.env` file with your PostgreSQL credentials
   - Change `SECRET_KEY` to a strong random string

7. **Run the server**
   ```bash
   python main.py
   ```
   
   Or use uvicorn directly:
   ```bash
   uvicorn main:app --reload
   ```

   The API will be available at `http://localhost:8000`
   - API Documentation: `http://localhost:8000/docs`
   - Alternative Documentation: `http://localhost:8000/redoc`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Open in browser**
   - Simply open `index.html` in your web browser
   - Or use a local server:
     ```bash
     # Python 3
     python -m http.server 8080
     
     # Node.js (if installed)
     npx http-server
     ```

3. **Access the application**
   - Open `http://localhost:8080` (or whatever port you used)

## API Endpoints

### Authentication

- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login user

### Users

- `GET /api/users/me` - Get current user information

### Expenses

- `GET /api/expenses` - Get all expenses for current user
- `GET /api/expenses/{expense_id}` - Get a specific expense
- `POST /api/expenses` - Create a new expense
- `PUT /api/expenses/{expense_id}` - Update an expense
- `DELETE /api/expenses/{expense_id}` - Delete an expense
- `GET /api/expenses/stats/summary` - Get expense statistics

### Health Check

- `GET /api/health` - Health check endpoint

## Usage Example

### Register and Login

1. Open the frontend (index.html)
2. Click on "Register" to create a new account
3. Enter your email, username, and password
4. You'll be logged in automatically

### Add Expense

1. Fill in the expense details:
   - **Title**: Name of the expense
   - **Amount**: Cost in dollars
   - **Category**: Select from predefined categories
   - **Description**: Optional details

2. Click "Add Expense"

### Manage Expenses

- **Edit**: Click the Edit button to modify an expense
- **Delete**: Click the Delete button to remove an expense
- **View Stats**: See total expenses and expense count in the stats cards

## Database Schema

### Users Table

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR UNIQUE,
    username VARCHAR UNIQUE,
    hashed_password VARCHAR,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Expenses Table

```sql
CREATE TABLE expenses (
    id SERIAL PRIMARY KEY,
    title VARCHAR,
    description VARCHAR,
    amount FLOAT,
    category VARCHAR,
    date TIMESTAMP DEFAULT NOW(),
    owner_id INTEGER FOREIGN KEY REFERENCES users(id),
    created_at TIMESTAMP DEFAULT NOW()
);
```

## Security Features

- ✅ JWT-based authentication
- ✅ Bcrypt password hashing (salted)
- ✅ CORS protection
- ✅ User data isolation (each user sees only their own expenses)
- ✅ HTTP Bearer token validation

## Common Issues & Solutions

### Issue: "Connection refused" error
**Solution:** Ensure PostgreSQL is running and the connection string in .env is correct

### Issue: "Database does not exist"
**Solution:** Create the database using `CREATE DATABASE expense_tracker;` in psql

### Issue: CORS errors in frontend
**Solution:** Ensure the backend is running on http://localhost:8000 and API_URL in index.html matches

### Issue: Token expired or invalid
**Solution:** Login again to get a fresh token

## Future Enhancements

- 📊 Advanced analytics and charts
- 📁 Expense budgets and alerts
- 📱 Mobile app version
- 💾 Data export (CSV, PDF)
- 🔔 Push notifications
- 🌙 Dark mode
- 📅 Date range filtering
- 🏷️ Custom categories

## License

MIT License

## Support

For issues or questions, please create an issue in the repository.
