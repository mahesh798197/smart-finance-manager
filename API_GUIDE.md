# Smart Finance Manager - API Documentation & Setup Guide

## ✅ System Status: FULLY OPERATIONAL

Your Smart Finance Manager application is now fully functional with:
- ✅ User Authentication (Signup/Signin/Signout)
- ✅ REST API for all financial data
- ✅ Database models and migrations
- ✅ Interactive dashboard with real-time charts
- ✅ Modern responsive UI/UX design

---

## 📝 Quick Start Guide

### 1. **Start the Development Server**
```bash
cd "c:\Users\MAHESH_YADAV798\Desktop\pyhtonlibs\Nandipeta finance"
python manage.py runserver
```
Server will run at: `http://127.0.0.1:8000`

### 2. **Access the Application**
- **Home Page:** http://127.0.0.1:8000
- **Admin Panel:** http://127.0.0.1:8000/admin
- **Dashboard:** http://127.0.0.1:8000/dashboard (after signup/signin)

### 3. **Create Admin Account (First Time Only)**
```bash
python manage.py createsuperuser
# Follow prompts to create admin account
# Then access: http://127.0.0.1:8000/admin
```

---

## 🔌 API Endpoints Reference

### Authentication
- **Signup:** `POST /signup`
- **Signin:** `POST /signin`
- **Signout:** `GET /signout`
- **Dashboard:** `GET /dashboard` (Requires login)

### Income Management
```
GET    /api/income/                           # List all income records
POST   /api/income/                           # Create new income
GET    /api/income/monthly_summary/           # Get monthly income (with params: month, year)
GET    /api/income/yearly_summary/            # Get yearly income with monthly breakdown
GET    /api/income/{id}/                      # Get specific income record
PUT    /api/income/{id}/                      # Update income record
DELETE /api/income/{id}/                      # Delete income record
```

### Expense Management
```
GET    /api/expense/                          # List all expenses
POST   /api/expense/                          # Create new expense
GET    /api/expense/monthly_summary/          # Get monthly expenses + categories (with params: month, year)
GET    /api/expense/yearly_summary/           # Get yearly expenses with monthly breakdown
GET    /api/expense/recent/                   # Get recent transactions (with param: limit)
GET    /api/expense/{id}/                     # Get specific expense
PUT    /api/expense/{id}/                     # Update expense
DELETE /api/expense/{id}/                     # Delete expense
```

### Budget Management
```
GET    /api/budget/                           # List all budgets
POST   /api/budget/                           # Create new budget
GET    /api/budget/monthly_budgets/           # Get month-specific budgets (with params: month, year)
GET    /api/budget/{id}/                      # Get specific budget
PUT    /api/budget/{id}/                      # Update budget
DELETE /api/budget/{id}/                      # Delete budget
```

### Savings Goals
```
GET    /api/savings-goal/                     # List all savings goals
POST   /api/savings-goal/                     # Create new savings goal
GET    /api/savings-goal/active_goals/        # Get only incomplete goals
GET    /api/savings-goal/{id}/                # Get specific goal
PUT    /api/savings-goal/{id}/                # Update goal
DELETE /api/savings-goal/{id}/                # Delete goal
```

---

## 📤 Sample API Requests

### Add Income Example
```bash
curl -X POST http://127.0.0.1:8000/api/income/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: YOUR_CSRF_TOKEN_HERE" \
  -d '{
    "amount": 50000,
    "source": "Monthly Salary",
    "date": "2024-01-15",
    "description": "January salary"
  }'
```

### Add Expense Example
```bash
curl -X POST http://127.0.0.1:8000/api/expense/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: YOUR_CSRF_TOKEN_HERE" \
  -d '{
    "amount": 500,
    "category": "Food",
    "description": "Lunch at restaurant",
    "date": "2024-01-15",
    "status": "Completed"
  }'
```

### Get Monthly Summary
```bash
curl http://127.0.0.1:8000/api/expense/monthly_summary/?month=1&year=2024
```

### Get Recent Transactions (Last 10)
```bash
curl http://127.0.0.1:8000/api/expense/recent/?limit=10
```

---

## 💾 Database Models

### Income Model
- `user` - ForeignKey to User
- `amount` - DecimalField (max 10 digits, 2 decimals)
- `source` - CharField (max 100 characters)
- `date` - DateField
- `description` - TextField (optional)
- `created_at` - Auto timestamp
- `updated_at` - Auto timestamp

### Expense Model
- `user` - ForeignKey to User
- `amount` - DecimalField
- `category` - Choice field (Food, Transport, Bills, Shopping, Entertainment, Education, Other)
- `description` - CharField
- `date` - DateField
- `status` - Choice field (Completed, Pending)
- `created_at` - Auto timestamp
- `updated_at` - Auto timestamp

### Budget Model
- `user` - ForeignKey to User
- `category` - CharField
- `limit` - DecimalField (monthly budget limit)
- `month` - IntegerField (1-12)
- `year` - IntegerField
- `created_at` - Auto timestamp

### SavingsGoal Model
- `user` - ForeignKey to User
- `title` - CharField
- `description` - TextField
- `target_amount` - DecimalField
- `current_amount` - DecimalField (starts at 0)
- `deadline` - DateField
- `created_at` - Auto timestamp

---

## 🎨 Dashboard Features

### Summary Cards
- **Monthly Income:** Total income for current month
- **Monthly Expenses:** Total expenses for current month
- **Savings:** Income minus expenses
- **Total Balance:** Cumulative balance over time

### Charts & Visualizations
- **Expense Pie Chart:** Category-wise expense breakdown (Food, Transport, Bills, Shopping, Entertainment, Education, Other)
- **Monthly Bar Chart:** Spending trends across 12 months of the year

### Data Tables
- **Recent Transactions:** Shows last 10 transactions with edit/delete actions
- **Budget Tracker:** Monthly budgets with progress bars and spent vs. limit display
- **Savings Goals:** Active goals with progress indicators

### Quick Actions
- **Add Income Button:** Open modal to add income
- **Add Expense Button:** Open modal to add expense
- **Set Budget Button:** Create monthly budget limit (coming soon)
- **Create Savings Goal:** Set new financial goal (coming soon)
- **Export Report:** Download financial summary (coming soon)

---

## 🔐 Authentication & Security

### CSRF Protection
All POST/PUT/DELETE requests require CSRF token:
- Token is automatically included in forms
- For API calls, extract from cookie `csrftoken`
- Add as header: `X-CSRFToken: <token_value>`

### Permission Classes
- All API endpoints require `IsAuthenticated` permission
- Only own data is accessible (filtered by `user=request.user`)
- Each user has isolated financial data

---

## 🧪 Testing the API

### Option 1: Use Postman/Insomnia
1. Start the development server
2. Import the API endpoints above
3. Create test requests with JSON body
4. Add CSRF token to headers

### Option 2: Use Python Requests Library
```python
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

# Login first
session = requests.Session()
session.post(f'{BASE_URL}/signin', data={
    'email': 'user@example.com',
    'password': 'password'
})

# Add income
response = session.post(f'{BASE_URL}/api/income/', json={
    'amount': 50000,
    'source': 'Salary',
    'date': '2024-01-15',
    'description': 'Test income'
})
print(response.json())
```

### Option 3: Use Django Admin
1. Create superuser: `python manage.py createsuperuser`
2. Login at `/admin`
3. Add/edit income, expenses, budgets directly

---

## 📊 Sample Data Setup

To populate the database with sample data:

```python
# Run Django shell
python manage.py shell

# Then execute:
from django.contrib.auth.models import User
from authentication.models import Income, Expense

user = User.objects.first()  # Use existing user

# Add sample income
Income.objects.create(
    user=user,
    amount=50000,
    source='Monthly Salary',
    date='2024-01-15',
    description='January salary'
)

# Add sample expense
Expense.objects.create(
    user=user,
    amount=500,
    category='Food',
    description='Lunch at restaurant',
    date='2024-01-15',
    status='Completed'
)
```

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'rest_framework'"
**Solution:** Install Django REST Framework
```bash
pip install djangorestframework
python manage.py migrate
```

### Issue: "CSRF token missing" on API requests
**Solution:** Include CSRF token in headers for POST/PUT/DELETE requests
```python
headers = {'X-CSRFToken': csrf_token}
```

### Issue: "Permission denied" at `/dashboard`
**Solution:** You must be logged in. Signup or signin first at `/signin`

### Issue: Charts not showing data
**Solution:** 
1. Ensure you've added income/expense records
2. Check browser console for JavaScript errors
3. Verify API endpoints are returning data (test with curl)
4. Hard refresh browser (Ctrl+Shift+R)

### Issue: API returns empty data
**Solution:** 
1. Make sure you're logged in (API requires authentication)
2. Check that data was created in the current month/year
3. Verify using Django admin at `/admin`

---

## 🚀 Next Steps

### Recommended Features to Implement:
1. **Dark Mode Toggle** - Add theme switcher
2. **Monthly Dropdown** - Select historical month to view
3. **Transaction Search & Filter** - By category, date range, amount
4. **Recurring Transactions** - Auto-create monthly utilities
5. **Budget Notifications** - Alert when budget exceeded
6. **PDF Export** - Download financial reports
7. **Category Customization** - Add custom expense categories
8. **Multi-currency Support** - Support different currencies
9. **Bank Account Integration** - Sync with bank accounts
10. **AI Insights** - Generate spending recommendations

---

## 📞 Technical Details

### Framework Stack
- **Backend:** Django 5.2.11 + Django REST Framework 3.16.1
- **Database:** SQLite (included)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Charts:** Chart.js 3.9.1
- **Icons:** Font Awesome 6.4.0

### File Structure
```
authentication/
├── models.py           # Income, Expense, Budget, SavingsGoal models
├── serializers.py      # DRF serializers for API
├── api_views.py        # ViewSets and API logic
├── views.py            # Authentication views
├── urls.py             # URL routing with API router
├── migrations/         # Database migrations

nandipeta_finance/
├── settings.py         # Django configuration + REST_FRAMEWORK
├── urls.py             # Main project URL routing

templates/authentication/
├── dashboard.html      # Main dashboard page
├── signin.html         # Login form
├── signup.html         # Registration form
├── index.html          # Home page
├── logout.html         # Logout success page

static/
├── css/                # Stylesheets
│   ├── style-dashboard.css
│   ├── common.css
│   └── style-*.css     # Page-specific styles
├── js/
│   └── dashboard.js    # Dashboard logic with API integration
└── images/             # Image assets
```

---

## ✨ Project Highlights

✅ **Complete Authentication System**
- Email verification with token links
- Secure password validation
- Session-based authentication

✅ **Professional Dashboard**
- Real-time chart updates
- Interactive transactions table
- Budget tracking with progress
- Savings goal monitoring

✅ **Robust REST API**
- Full CRUD operations
- Custom aggregation endpoints
- Financial calculations (monthly, yearly summaries)
- Spending insights generation

✅ **Modern UI/UX**
- Responsive design (desktop, tablet, mobile)
- Smooth animations and transitions
- Indian Rupee (₹) formatting
- Dark sidebar with gradient theme

---

**Your Smart Finance Manager is ready to use! 🚀**

For questions or issues, check the troubleshooting section above.
