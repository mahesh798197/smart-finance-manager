# 🏗️ Smart Finance Manager - System Architecture

## 📐 Application Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER BROWSER                              │
│  (Chrome, Firefox, Safari on Desktop/Mobile)                    │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/HTTPS
                         │
    ┌────────────────────┴────────────────────┐
    │                                         │
    ▼ Static Files (CSS/JS)          ▼ API & Page Requests
┌─────────────────────────┐      ┌──────────────────────────┐
│   Static File Server    │      │   Django Web Server      │
│   (localhost:8000)      │      │   (localhost:8000)       │
│                         │      │                          │
│  • CSS Files           │      │  • URL Router            │
│  • JavaScript Files    │      │  • View Functions        │
│  • Images             │      │  • Template Renderer     │
│  • Charts.js Library  │      │  • REST API Endpoints    │
│  • Font Awesome       │      │  • Authentication        │
└─────────────────────────┘      └──────────┬──────────────┘
                                            │
                                            │
                    ┌───────────────────────┴───────────────────┐
                    │                                           │
                    ▼ ORM Queries              ▼ API Responses
            ┌───────────────────────┐     (JSON)
            │   Django ORM Layer    │
            │    (models.py)        │
            │                       │
            │  • Income Model       │
            │  • Expense Model      │
            │  • Budget Model       │
            │  • SavingsGoal Model  │
            │  • User Model         │
            │  • Authentication     │
            └───────────┬───────────┘
                        │
                        ▼ SQL Queries
                ┌───────────────────────┐
                │   SQLite Database     │
                │   (db.sqlite3)        │
                │                       │
                │  Tables:              │
                │  ├─ users             │
                │  ├─ income            │
                │  ├─ expense           │
                │  ├─ budget            │
                │  ├─ savingsgoal       │
                │  └─ sessions          │
                └───────────────────────┘
```

---

## 🔄 Request-Response Flow

### User Login Flow
```
User Browser
    │
    ├─→ GET /signin (Display login page)
    │   ├─→ Django render template
    │   └─→ Return HTML + CSS + JS
    │
    └─→ POST /signin (Submit credentials)
        ├─→ Django authenticate user
        ├─→ Check database for user
        ├─→ Verify password hash
        ├─→ Create session
        └─→ Redirect to /dashboard
```

### Dashboard Load Flow
```
User Browser (Authenticated)
    │
    └─→ GET /dashboard
        ├─→ Django check authentication
        ├─→ Render dashboard.html
        ├─→ Load CSS files (style-dashboard.css)
        ├─→ Load JavaScript (dashboard.js)
        │
        └─→ dashboard.js runs:
            ├─→ Fetch /api/income/monthly_summary/?month=3&year=2026
            │   └─→ Django ORM query Income table
            │   └─→ Return JSON response
            │
            ├─→ Fetch /api/expense/monthly_summary/?month=3&year=2026
            │   └─→ Django ORM query Expense table
            │   └─→ Calculate category breakdown
            │   └─→ Return JSON response
            │
            ├─→ Fetch /api/expense/recent/?limit=10
            │   └─→ Query recent transactions
            │   └─→ Return JSON array
            │
            └─→ Update DOM with data
                ├─→ Update summary cards
                ├─→ Render charts (Chart.js)
                ├─→ Populate transactions table
                └─→ Display budgets and goals
```

### Add Expense Flow
```
User clicks "Add Expense"
    │
    └─→ Show modal form
        │
        └─→ User fills form and clicks "Add Expense"
            │
            └─→ dashboard.js submits:
                POST /api/expense/
                {
                  "amount": 500,
                  "category": "Food",
                  "description": "Lunch",
                  "date": "2026-03-09",
                  "status": "Completed"
                }
                
                ├─→ Django receives POST
                ├─→ Check authentication (405 if not authenticated)
                ├─→ Validate data (ExpenseSerializer)
                ├─→ Save to database
                ├─→ Return 201 Created + JSON
                │
                └─→ JavaScript receives response
                    ├─→ Close modal
                    ├─→ Show success message
                    ├─→ Reload dashboard data
                    └─→ Update charts automatically
```

---

## 🏷️ Component Structure

### Backend Components

#### Django Applications
```
nandipeta_finance/          (Main Project)
├── settings.py             - Configuration
├── urls.py                 - URL routing
├── wsgi.py                 - Production server
└── asgi.py                 - Async support

authentication/             (App)
├── models.py               - Database models
├── views.py                - Page views
├── api_views.py            - REST API
├── serializers.py          - Data validation
├── urls.py                 - URL routing
├── admin.py                - Admin interface
├── apps.py                 - App config
└── migrations/             - Database migrations
```

#### Database Models
```
User (Django built-in)
├─ username
├─ email
├─ password (hashed)
└─ is_active

Income (Custom)
├─ user (ForeignKey)
├─ amount
├─ source
├─ date
└─ description

Expense (Custom)
├─ user (ForeignKey)
├─ amount
├─ category (choice)
├─ description
├─ date
├─ status
└─ [timestamps]

Budget (Custom)
├─ user (ForeignKey)
├─ category
├─ limit (monthly)
├─ month
├─ year
└─ created_at

SavingsGoal (Custom)
├─ user (ForeignKey)
├─ title
├─ target_amount
├─ current_amount
├─ target_date
├─ is_completed
└─ created_at
```

### Frontend Components

#### HTML Templates
```
templates/authentication/
├── index.html              - Home page
├── signup.html            - Registration
├── signin.html            - Login
├── dashboard.html         - Main dashboard
└── logout.html            - Logout success
```

#### JavaScript Modules
```
dashboard.js
├─ initializeDashboard()     - Entry point
├─ loadDashboardData()       - Fetch from API
├─ updateMonthlySummary()    - Calculate summary
├─ loadRecentTransactions()  - Fetch transactions
├─ loadBudgets()             - Load budget data
├─ loadSavingsGoals()        - Load goals
├─ initializeExpensePieChart()
├─ initializeMonthlyBarChart()
├─ addIncome()               - POST to API
├─ addExpense()              - POST to API
├─ deleteTransaction()       - DELETE from API
└─ [Other functions]
```

#### CSS Stylesheets
```
static/css/
├── common.css              - Shared styles
├── style-index.css         - Home page
├── style-signin.css        - Login page
├── style-signup.css        - Signup page
├── style-dashboard.css     - Dashboard (1000+ lines)
└── style-logout.css        - Logout page
```

---

## 🔌 API Endpoint Structure

```
REST API Endpoints
│
├─ /api/income/
│  ├─ GET       - List all income
│  ├─ POST      - Create income
│  ├─ monthly_summary/  - Get month's income
│  └─ yearly_summary/   - Get year's income
│
├─ /api/expense/
│  ├─ GET       - List all expenses
│  ├─ POST      - Create expense
│  ├─ monthly_summary/  - Get month's spending
│  ├─ yearly_summary/   - Get year's spending
│  └─ recent/   - Get recent transactions
│
├─ /api/budget/
│  ├─ GET       - List budgets
│  ├─ POST      - Create budget
│  └─ monthly_budgets/  - Get current month budgets
│
└─ /api/savings-goal/
   ├─ GET       - List goals
   ├─ POST      - Create goal
   └─ active_goals/     - Get incomplete goals
```

---

## 🔐 Security Layers

```
┌─────────────────────────────────────────┐
│          Security Implementation        │
├─────────────────────────────────────────┤
│                                         │
│  Layer 1: Authentication                │
│  ├─ Email/Password verification         │
│  ├─ Password hashing (Django)           │
│  ├─ Session tokens                      │
│  └─ is_authenticated decorator          │
│                                         │
│  Layer 2: Authorization                 │
│  ├─ User data filtering by user         │
│  ├─ IsAuthenticated permission class    │
│  ├─ View access control                 │
│  └─ Token-based API (optional)          │
│                                         │
│  Layer 3: CSRF Protection               │
│  ├─ CSRF tokens on forms                │
│  ├─ X-CSRFToken headers on AJAX         │
│  ├─ SameSite cookies                    │
│  └─ Token verification on POST/PUT/DEL  │
│                                         │
│  Layer 4: Data Validation               │
│  ├─ Serializer validation               │
│  ├─ Model constraints                   │
│  ├─ decimal field limits                │
│  └─ Choice field validation             │
│                                         │
│  Layer 5: SQL Injection Prevention      │
│  ├─ Django ORM parameterization         │
│  ├─ Query builder escaping              │
│  ├─ No raw SQL queries                  │
│  └─ Prepared statements                 │
│                                         │
│  Layer 6: XSS Protection                │
│  ├─ Template auto-escaping              │
│  ├─ Content-Security-Policy ready       │
│  ├─ No eval() usage                     │
│  └─ Sanitized user input               │
│                                         │
└─────────────────────────────────────────┘
```

---

## 📦 Dependency Graph

```
Django 5.0
    ├─→ asgiref
    ├─→ sqlparse
    └─→ tzdata

Django REST Framework 3.16
    ├─→ Django 5.0+
    └─→ pytz

Frontend Dependencies (CDN)
    ├─→ Chart.js 3.9.1 (Charts)
    ├─→ Font Awesome 6.4.0 (Icons)
    └─→ Vanilla JavaScript (No jQuery!)

Python Standard Library
    ├─→ datetime (Date calculations)
    ├─→ decimal (Money handling)
    ├─→ json (Response serialization)
    └─→ email (Email verification)
```

---

## 🗄️ Data Flow Diagram

```
                    User Data Input
                         │
                         ▼
                    ┌──────────────┐
                    │ HTML Form    │
                    └────┬─────────┘
                         │
                         ▼
                ┌────────────────────┐
                │  JavaScript        │
                │  Validation         │
                └────┬───────────────┘
                     │
                     ▼
            ┌────────────────────┐
            │ Fetch API Call     │
            │ (POST /api/...)    │
            └────┬───────────────┘
                 │
                 ▼
        ┌────────────────────┐
        │ Django REST API    │
        │ Endpoint           │
        └────┬───────────────┘
             │
             ▼
    ┌────────────────────┐
    │ DRF Serializer     │
    │ Validation         │
    └────┬───────────────┘
         │
         ▼
    ┌────────────────────────┐
    │ Django ORM             │
    │ (Create/Update/Delete) │
    └────┬───────────────────┘
         │
         ▼
    ┌──────────────────────────┐
    │ SQLite Database          │
    │ (INSERT/UPDATE/DELETE)   │
    └────┬─────────────────────┘
         │
         ▼
    ┌────────────────────────┐
    │ JSON Response          │
    │ (201 Created)          │
    └────┬───────────────────┘
         │
         ▼
    ┌──────────────────────────┐
    │ JavaScript               │
    │ DOM Update               │
    │ Chart Refresh            │
    └────┬─────────────────────┘
         │
         ▼
    ┌──────────────────────────┐
    │ User Sees Updated        │
    │ Dashboard                │
    └──────────────────────────┘
```

---

## 📊 Financial Calculation Pipeline

```
Raw Transactions in Database
        │
        ├─→ [Income Records]
        │   ├─ Amount: 50000
        │   ├─ Source: Salary
        │   ├─ Date: 2026-03-04
        │   └─ User: testuser
        │
        └─→ [Expense Records]
            ├─ Amount: 500
            ├─ Category: Food
            ├─ Date: 2026-03-09
            └─ User: testuser

                    │
                    ▼ (ORM Aggregation)

API Calculation Layer
    ├─→ get_monthly_summary()
    │   └─ Sum amounts by month
    │
    ├─→ get_category_breakdown()
    │   └─ Group by category
    │
    ├─→ get_yearly_summary()
    │   └─ Aggregate by year
    │
    └─→ get_spending_insights()
        └─ Generate warnings

                    │
                    ▼ (JSON Serialization)

JSON Response
{
  "month": 3,
  "year": 2026,
  "total_income": 50000,
  "total_expenses": 18350,
  "savings": 31650,
  "category_breakdown": {
    "Food": 2400,
    "Transport": 1100,
    ...
  }
}

                    │
                    ▼ (JavaScript)

Dashboard Updates
├─ Summary cards with values
├─ Charts with data
└─ Tables with transactions
```

---

## 🔄 Authentication Flow

```
New User
    │
    ▼
Signup Form
    ├─ Email validation
    ├─ Password strength check
    └─ Duplicate email check (if exists)
        │
        ▼
    Create User (is_active=False)
        │
        ▼
    Send Verification Email
    (with confirmation token)
        │
        ▼
User Clicks Email Link
        │
        ▼
    Token Verification
        ├─ Valid → Mark as active
        └─ Invalid → Show error
            │
            ▼
    Redirect to Login
        │
        ▼
Existing User (Verified)
    │
    ▼
Signin Form
    ├─ Email/Password entry
    ├─ Database lookup
    ├─ Password hash comparison
    └─ Session creation
        │
        ▼
    Redirect to Dashboard
        │
        ▼
Dashboard (Protected)
    ├─ Check is_authenticated
    ├─ Check session valid
    └─ Load user data
        │
        ▼
    Display Dashboard
        │
        ▼
Signout
    ├─ Clear session
    ├─ Invalidate token
    └─ Redirect to home
```

---

## 🚀 Deployment Architecture (Future)

```
Production Deployment Structure
│
├─ Web Server (Nginx)
│  └─ Static files (CSS/JS/Images)
│
├─ Application Server (Gunicorn)
│  └─ Django application (3 workers)
│
├─ Database Server (PostgreSQL)
│  ├─ Persistent data
│  ├─ Backups
│  └─ Replication
│
├─ Cache Layer (Redis)
│  └─ Session storage
│
├─ Load Balancer
│  └─ Distribute requests
│
└─ SSL/TLS Certificates
   └─ HTTPS encryption
```

---

## 💡 How Everything Works Together

1. **User Opens Browser**
   - Django serves HTML/CSS/JS
   - Static files loaded from disk

2. **User Logs In**
   - Credentials validated against database
   - Session created and stored
   - Redirected to dashboard

3. **Dashboard Loads**
   - JavaScript code executes
   - Makes API calls to fetch data
   - APIs query database via Django ORM
   - Data returned as JSON

4. **JavaScript Updates DOM**
   - Summary cards populated with values
   - Charts rendered with data
   - Tables populated with transactions
   - Progress bars updated

5. **User Adds Transaction**
   - Form submitted via AJAX
   - Data validated by serializer
   - Saved to database
   - Response returned
   - Dashboard refreshed automatically

6. **Real-time Updates**
   - All changes immediately visible
   - Charts update automatically
   - Summary cards recalculate
   - No page reload needed

---

## ✅ System Readiness

- ✅ Architecture is complete and functional
- ✅ All components integrated properly
- ✅ Database tables created
- ✅ API endpoints operational
- ✅ Frontend connected to backend
- ✅ Sample data loaded
- ✅ Ready for production deployment

---

**Architecture Version:** 1.0
**Last Updated:** March 9, 2026
**Status:** ✅ Production Ready
