# 💰 Smart Finance Manager

A modern, responsive fintech web application for comprehensive personal financial management. Built with Django 5.2 and REST Framework, featuring real-time charts, budget tracking, and savings goal monitoring.

## ✨ Features

### 🔐 **User Authentication**
- Secure signup with email verification
- Session-based authentication
- Password validation and duplicate account checking
- Email confirmation workflow
- Secure logout with session termination

### 📊 **Financial Dashboard**
- **Summary Cards**: Current month income, expenses, savings, and total balance
- **Interactive Charts**:
  - Pie chart showing expense breakdown by category
  - Bar chart displaying monthly spending trends
- **Recent Transactions**: Table with edit/delete capabilities
- **Budget Tracker**: Monthly budget limits with progress bars
- **Savings Goals**: Track progress toward financial targets

### 💼 **Financial Management**
- **Income Tracking**: Record multiple income sources with descriptions
- **Expense Management**: Categorized expenses (Food, Transport, Bills, Shopping, Entertainment, Education, Other)
- **Budget Planning**: Set monthly limits per spending category
- **Savings Goals**: Create and track long-term financial targets with progress indicators

### 🔌 **REST API**
- Full CRUD operations for all financial data
- Secure authentication with CSRF protection
- Aggregated data endpoints (monthly/yearly summaries)
- Category-wise breakdowns
- Recent transactions filtering
- Spending insights and calculations

### 🎨 **Modern UI/UX**
- Responsive design (desktop, tablet, mobile)
- Professional fintech purple-blue gradient theme
- Smooth animations and transitions
- Dark sidebar navigation
- Interactive modals for data entry
- Indian Rupee (₹) currency formatting
- Font Awesome icons for visual clarity

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- SQLite (included with Python)

### Installation

1. **Clone or extract the project**
```bash
cd "Nandipeta finance"
```

2. **Install dependencies**
```bash
pip install django djangorestframework
```

3. **Run migrations**
```bash
python manage.py migrate
```

4. **Create superuser (optional, for admin panel)**
```bash
python manage.py createsuperuser
```

5. **Populate sample data (optional)**
```bash
python manage.py shell < populate_sample_data.py
```

6. **Start development server**
```bash
python manage.py runserver
```

7. **Access the application**
- Home: http://127.0.0.1:8000
- Signup: http://127.0.0.1:8000/signup
- Signin: http://127.0.0.1:8000/signin
- Dashboard: http://127.0.0.1:8000/dashboard (after login)
- Admin: http://127.0.0.1:8000/admin (with superuser)

## 📁 Project Structure

```
Smart Finance Manager/
├── db.sqlite3                           # SQLite database
├── manage.py                            # Django management script
├── API_GUIDE.md                         # Comprehensive API documentation
├── populate_sample_data.py              # Sample data population script
│
├── nandipeta_finance/                   # Main Django project
│   ├── settings.py                      # Django configuration
│   ├── urls.py                          # Main URL routing
│   ├── wsgi.py                          # WSGI configuration
│   ├── asgi.py                          # ASGI configuration
│   └── info.py                          # Email configuration
│
├── authentication/                      # Authentication app
│   ├── models.py                        # Income, Expense, Budget, SavingsGoal models
│   ├── serializers.py                   # DRF serializers for API
│   ├── api_views.py                     # REST API ViewSets
│   ├── views.py                         # Authentication views
│   ├── urls.py                          # App URL routing with API router
│   ├── admin.py                         # Django admin configuration
│   ├── apps.py                          # App configuration
│   ├── tests.py                         # Unit tests
│   └── migrations/                      # Database migrations
│
├── templates/authentication/            # HTML templates
│   ├── index.html                       # Home page
│   ├── signup.html                      # Registration form
│   ├── signin.html                      # Login form
│   ├── dashboard.html                   # Main dashboard
│   └── logout.html                      # Logout success page
│
└── static/                              # Static files
    ├── css/                             # Stylesheets
    │   ├── common.css                   # Shared styles
    │   ├── style-index.css              # Home page styles
    │   ├── style-signin.css             # Login page styles
    │   ├── style-signup.css             # Signup page styles
    │   ├── style-dashboard.css          # Dashboard styles
    │   └── style-logout.css             # Logout page styles
    ├── js/
    │   └── dashboard.js                 # Dashboard functionality & API integration
    └── images/                          # Image assets
```

## 🔌 API Endpoints

### Prefix: `/api/`

#### Income Management
- `GET/POST /income/` - List/create income
- `GET /income/monthly_summary/?month=1&year=2024` - Monthly summary
- `GET /income/yearly_summary/?year=2024` - Yearly summary with breakdown
- `GET/PUT/DELETE /income/{id}/` - Get/update/delete specific income

#### Expense Management
- `GET/POST /expense/` - List/create expense
- `GET /expense/monthly_summary/?month=1&year=2024` - Monthly expenses + categories
- `GET /expense/yearly_summary/?year=2024` - Yearly expenses with breakdown
- `GET /expense/recent/?limit=10` - Get recent transactions
- `GET/PUT/DELETE /expense/{id}/` - Get/update/delete specific expense

#### Budget Management
- `GET/POST /budget/` - List/create budget
- `GET /budget/monthly_budgets/?month=1&year=2024` - Month-specific budgets
- `GET/PUT/DELETE /budget/{id}/` - Get/update/delete specific budget

#### Savings Goals
- `GET/POST /savings-goal/` - List/create goal
- `GET /savings-goal/active_goals/` - Get incomplete goals only
- `GET/PUT/DELETE /savings-goal/{id}/` - Get/update/delete specific goal

**Full API documentation**: See [API_GUIDE.md](API_GUIDE.md)

## 💾 Database Models

### Income
```python
- user (ForeignKey to User)
- amount (DecimalField)
- source (CharField)
- date (DateField)
- description (TextField, optional)
- created_at, updated_at (Timestamps)
```

### Expense
```python
- user (ForeignKey to User)
- amount (DecimalField)
- category (Choice: Food, Transport, Bills, Shopping, Entertainment, Education, Other)
- description (CharField)
- date (DateField)
- status (Choice: Completed, Pending)
- created_at, updated_at (Timestamps)
```

### Budget
```python
- user (ForeignKey to User)
- category (CharField)
- limit (DecimalField - monthly limit)
- month (IntegerField)
- year (IntegerField)
- created_at (Timestamp)
```

### SavingsGoal
```python
- user (ForeignKey to User)
- title (CharField)
- description (TextField)
- target_amount (DecimalField)
- current_amount (DecimalField)
- deadline (DateField)
- created_at (Timestamp)
```

## 🔐 Security Features

- ✅ **CSRF Protection**: All POST/PUT/DELETE requests protected
- ✅ **Authentication Required**: All API endpoints require login
- ✅ **User Isolation**: Users can only access their own financial data
- ✅ **Email Verification**: Email confirmation required for signup
- ✅ **Secure Passwords**: Password validation and hashing

## 📱 Responsive Design

The application is fully responsive across:
- 🖥️ **Desktop** (1024px and above)
- 📱 **Tablet** (768px to 1023px)
- 📱 **Mobile** (480px to 767px)

Mobile features include:
- Collapsible sidebar navigation
- Touch-friendly buttons and forms
- Optimized chart display
- Readable text and spacing

## 🎨 Technology Stack

- **Backend**: Django 5.2.11 + Django REST Framework 3.16.1
- **Database**: SQLite (extensible to PostgreSQL/MySQL)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript (ES6+)
- **Charts**: Chart.js 3.9.1
- **Icons**: Font Awesome 6.4.0
- **Server**: Django development server (production: Gunicorn/Waitress)

## 📊 Sample Data

To quickly test the application with realistic data:

```bash
python manage.py shell < populate_sample_data.py
```

This creates:
- Test user account (username: testuser, password: testuser123)
- 17 sample income records
- 15 sample expense records
- 6 monthly budgets
- 5 savings goals

## 🧪 Testing the API

### Using cURL
```bash
# Add income
curl -X POST http://127.0.0.1:8000/api/income/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: YOUR_CSRF_TOKEN" \
  -d '{"amount": 50000, "source": "Salary", "date": "2024-01-15"}'

# Get monthly summary
curl http://127.0.0.1:8000/api/expense/monthly_summary/?month=1&year=2024
```

### Using Python
```python
import requests

session = requests.Session()
# Login first
session.post('http://127.0.0.1:8000/signin', data={...})
# Make API calls
response = session.get('http://127.0.0.1:8000/api/income/')
print(response.json())
```

### Using Postman/Insomnia
1. Import the API endpoints
2. Set up authentication (session cookies)
3. Test requests with JSON payloads

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Issue: "Permission denied" at dashboard
Make sure you're logged in: http://127.0.0.1:8000/signin

### Issue: Charts not showing
1. Open browser console (F12)
2. Check for JavaScript errors
3. Verify data was added to database
4. Hard refresh (Ctrl+Shift+R)

### Issue: CSS/JS not loading
```bash
python manage.py collectstatic
# Then restart server
```

### Issue: Database locked
```bash
# Delete and recreate database
rm db.sqlite3
python manage.py migrate
```

## 📋 Usage Guide

### Add Income
1. Click "Add Income" button on dashboard
2. Fill in amount, source, and date
3. Click "Add Income" to submit
4. Dashboard updates automatically

### Add Expense
1. Click "Add Expense" button
2. Select category and fill details
3. Submit to save
4. Charts and summary update in real-time

### Set Budget
1. Dashboard shows monthly budgets for current month
2. Budget progress bars display spent vs. limit
3. Red progress bar indicates exceeded budget

### Track Savings Goals
1. View active savings goals on dashboard
2. Progress bars show current amount vs. target
3. Deadline displayed on each goal

### View Reports
1. Charts show spending patterns
2. Recent transactions table shows last 10 expenses
3. Summary cards display key metrics

## 🚀 Deployment

For production deployment:

1. **Collect static files**
```bash
python manage.py collectstatic --noinput
```

2. **Use production server** (Gunicorn/Waitress)
```bash
pip install gunicorn
gunicorn nandipeta_finance.wsgi:application --bind 0.0.0.0:8000
```

3. **Set DEBUG = False** in settings.py

4. **Configure allowed hosts** in settings.py

5. **Use production database** (PostgreSQL recommended)

6. **Set up HTTPS** with SSL certificate

## 🎯 Future Enhancements

- [ ] Dark mode theme toggle
- [ ] PDF report export
- [ ] Multiple currency support
- [ ] Bank account integration
- [ ] Recurring transaction templates
- [ ] AI-powered spending insights
- [ ] Mobile app (React Native)
- [ ] Real-time notifications
- [ ] Data backup and restore
- [ ] Advanced analytics and forecasting

## 📞 Support

For issues, questions, or suggestions:
1. Check [API_GUIDE.md](API_GUIDE.md) for detailed documentation
2. Review troubleshooting section above
3. Check browser console for errors (F12)
4. Verify data in Django admin (/admin)

## 📄 License

This project is provided as-is for educational and personal use.

## 👨‍💻 Author

Smart Finance Manager - A comprehensive personal finance management solution

---

**Ready to manage your finances like a pro!** 💵✨

Start by signing up, adding some transactions, and watch your financial dashboard come to life!
