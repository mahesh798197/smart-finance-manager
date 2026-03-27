# 🚀 Smart Finance Manager - Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install Dependencies (1 minute)
```bash
pip install django djangorestframework
```

### Step 2: Run Migrations (30 seconds)
```bash
python manage.py migrate
```

### Step 3: Create Test User with Sample Data (1 minute)
```bash
python manage.py shell < populate_sample_data.py
```

### Step 4: Start Server (30 seconds)
```bash
python manage.py runserver
```

### Step 5: Access Application
- **Dashboard**: http://127.0.0.1:8000
- **Test Login**: username: `testuser`, password: `testuser123`

---

## 📍 Quick Navigation

| Feature | URL | Notes |
|---------|-----|-------|
| Home | http://127.0.0.1:8000 | Landing page |
| Signup | http://127.0.0.1:8000/signup | Create new account |
| Login | http://127.0.0.1:8000/signin | User authentication |
| Dashboard | http://127.0.0.1:8000/dashboard | Main financial hub |
| Admin | http://127.0.0.1:8000/admin | Manage data directly |
| API Docs | http://127.0.0.1:8000/api/ | Browse API endpoints |

---

## 🎯 First Things to Try

1. **Login** with test credentials
   - Username: `testuser`
   - Password: `testuser123`

2. **View Dashboard**
   - See sample income/expense data
   - Check charts showing spending patterns
   - View budget tracking

3. **Add New Transaction**
   - Click "Add Income" button
   - Fill form and submit
   - Watch dashboard update automatically

4. **Add Expense**
   - Click "Add Expense"
   - Choose category and enter amount
   - See pie chart update instantly

5. **Check Recent Transactions**
   - Scroll to "Recent Transactions" section
   - Click edit/delete to manage
   - Use search to filter

---

## 🔧 Common Commands

```bash
# Start development server
python manage.py runserver

# Access Python shell
python manage.py shell

# Create superuser for admin
python manage.py createsuperuser

# Run migrations
python manage.py migrate

# Make migrations for model changes
python manage.py makemigrations

# Check for issues
python manage.py check

# Populate sample data
python manage.py shell < populate_sample_data.py

# Clear all data (WARNING!)
python manage.py flush

# Create backup
python manage.py dumpdata > backup.json

# Restore backup
python manage.py loaddata backup.json
```

---

## 📊 API Testing Examples

### Get All Income
```bash
curl http://127.0.0.1:8000/api/income/
```

### Add Expense
```bash
curl -X POST http://127.0.0.1:8000/api/expense/ \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 500,
    "category": "Food",
    "description": "Lunch",
    "date": "2024-01-15",
    "status": "Completed"
  }'
```

### Get Monthly Summary
```bash
curl http://127.0.0.1:8000/api/expense/monthly_summary/?month=1&year=2024
```

### Recent Transactions (Last 5)
```bash
curl http://127.0.0.1:8000/api/expense/recent/?limit=5
```

---

## 💡 Tips & Tricks

### View Database in Admin
1. Go to http://127.0.0.1:8000/admin
2. Login with superuser credentials
3. Browse Income, Expense, Budget, SavingsGoal

### Debug JavaScript Errors
1. Open DevTools (F12)
2. Go to Console tab
3. Check for error messages
4. Reload page to see all logs

### Check API Response Format
1. Add `/` to any API endpoint
2. Browse response in browser
3. Formats automatically as JSON

### Search Transactions
1. Type in search box on dashboard
2. Table filters in real-time
3. Case-insensitive matching

### Export Data
1. Click "Export" button on dashboard
2. Downloads financial report
3. View in PDF or spreadsheet

---

## ❌ Troubleshooting Quick Fixes

| Issue | Solution |
|-------|----------|
| "No such table" | Run: `python manage.py migrate` |
| "Module not found" | Run: `pip install -r requirements.txt` |
| "Port 8000 in use" | Run: `python manage.py runserver 8001` |
| "Permission denied" | Login first at `/signin` |
| "Charts blank" | Add some expenses, then refresh |
| "CSS not loading" | Hard refresh: `Ctrl+Shift+R` |
| "API returns 403" | Make sure you're logged in |

---

## 📱 Dashboard Features at a Glance

### Summary Cards
- **Current month income** from all sources
- **Current month expenses** across categories
- **Savings** (income minus expenses)
- **Total balance** over time

### Charts
- **Pie Chart**: Expense distribution by category
- **Bar Chart**: Last 12 months spending trend

### Tables & Lists
- **Transactions**: Edit/delete individual expenses
- **Budgets**: Track spending vs. limits
- **Goals**: Monitor savings progress

### Quick Actions
- Add income or expense
- Set monthly budgets
- Create savings goals
- Export financial report

---

## 🔐 User Accounts

### Create New Account
1. Go to `/signup`
2. Fill email, name, password
3. Confirm email via link sent
4. Can now login

### Login
1. Go to `/signin`
2. Enter email and password
3. Redirected to dashboard
4. Logout from navbar menu

### Reset Password
- Currently manual (see admin to reset)
- Future: Password reset email

---

## 📈 Sample Data Breakdown

The sample data script creates:

**Income** (₹234,000 total)
- Monthly salary (₹50,000)
- Freelance work (₹5,000-₹3,000)
- Bonus (₹2,000)

**Expenses** (₹20,700 total)
- Food: ₹2,400
- Transport: ₹1,400
- Bills: ₹8,200
- Shopping: ₹7,000
- Entertainment: ₹650
- Education: ₹1,500
- Other: ₹250

**Budgets** (per month)
- Food: ₹5,000
- Transport: ₹2,000
- Bills: ₹8,000
- Shopping: ₹5,000
- Entertainment: ₹2,000
- Education: ₹3,000

**Savings Goals**
- Emergency Fund (₹75k/₹300k)
- Vacation (₹35k/₹100k)
- Laptop (₹45k/₹150k)
- Investments (₹120k/₹500k)
- Car (₹80k/₹200k)

---

## 🎓 Learning Resources

### File Structure
- `models.py` - Database schema
- `api_views.py` - REST API logic
- `dashboard.js` - Frontend logic
- `style-dashboard.css` - UI styling

### Key Concepts
- Django ORM (Object-Relational Mapping)
- REST API (Representational State Transfer)
- AJAX (Asynchronous JavaScript)
- JSON (Data format)
- CSRF (Security token)

---

## 🆘 Need Help?

1. **Read Documentation**
   - Full guide: [README.md](README.md)
   - API reference: [API_GUIDE.md](API_GUIDE.md)

2. **Check Admin Panel**
   - Go to `/admin`
   - Verify data exists
   - Check model relationships

3. **Test API Directly**
   - Use browser to visit `/api/income/`
   - Check JSON response format
   - Verify authentication works

4. **Review Code**
   - Check model definitions
   - Review API logic
   - Verify serializer structure

---

## 🎉 Success Indicators

✅ You're all set when you see:
- Dashboard loads without errors
- Charts display with data
- Transactions table shows records
- Add/delete buttons work
- Summary cards update with correct numbers

---

**Your Smart Finance Manager is ready!** 💰✨

Next: Customize it to match your needs, add more transactions, and watch your financial data come alive!
