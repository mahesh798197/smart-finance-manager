#!/usr/bin/env python
"""
Smart Finance Manager - Sample Data Populator

This script populates the database with realistic sample financial data
for testing and demonstration purposes.

Usage:
    python manage.py shell < populate_sample_data.py
    
Or:
    python manage.py shell
    >>> exec(open('populate_sample_data.py').read())
"""

from django.contrib.auth.models import User
from authentication.models import Income, Expense, Budget, SavingsGoal
from datetime import datetime, timedelta
from decimal import Decimal
import random

print("=" * 60)
print("Smart Finance Manager - Sample Data Population Script")
print("=" * 60)

# Get or create a test user
user, created = User.objects.get_or_create(
    username='testuser',
    defaults={
        'email': 'test@example.com',
        'first_name': 'Test',
        'last_name': 'User',
        'is_active': True
    }
)

if created:
    user.set_password('testuser123')
    user.save()
    print(f"✓ Created test user: testuser (password: testuser123)")
else:
    print(f"✓ Using existing user: {user.username}")

# Clear existing data for this user
Income.objects.filter(user=user).delete()
Expense.objects.filter(user=user).delete()
Budget.objects.filter(user=user).delete()
SavingsGoal.objects.filter(user=user).delete()

print("\nClearing old test data...")

# ============================================================================
# SAMPLE INCOME DATA
# ============================================================================
print("\n" + "=" * 60)
print("Adding Income Records")
print("=" * 60)

income_data = [
    {'amount': 50000, 'source': 'Monthly Salary', 'days_ago': 5, 'description': 'January salary'},
    {'amount': 5000, 'source': 'Freelance Work', 'days_ago': 15, 'description': 'Website project'},
    {'amount': 2000, 'source': 'Bonus', 'days_ago': 30, 'description': 'Performance bonus'},
    {'amount': 48000, 'source': 'Monthly Salary', 'days_ago': 35, 'description': 'December salary'},
    {'amount': 3000, 'source': 'Freelance Work', 'days_ago': 45, 'description': 'Consulting work'},
]

for data in income_data:
    date = datetime.now() - timedelta(days=data['days_ago'])
    income = Income.objects.create(
        user=user,
        amount=Decimal(str(data['amount'])),
        source=data['source'],
        date=date.date(),
        description=data['description']
    )
    print(f"✓ Added Income: ₹{data['amount']} from {data['source']} on {date.date()}")

# ============================================================================
# SAMPLE EXPENSE DATA
# ============================================================================
print("\n" + "=" * 60)
print("Adding Expense Records")
print("=" * 60)

expense_data = [
    # Recent expenses
    {'amount': 450, 'category': 'Food', 'description': 'Lunch at restaurant', 'days_ago': 2, 'status': 'Completed'},
    {'amount': 500, 'category': 'Transport', 'description': 'Fuel for car', 'days_ago': 3, 'status': 'Completed'},
    {'amount': 1200, 'category': 'Bills', 'description': 'Electricity bill', 'days_ago': 4, 'status': 'Completed'},
    {'amount': 2000, 'category': 'Shopping', 'description': 'Clothes shopping', 'days_ago': 5, 'status': 'Completed'},
    {'amount': 300, 'category': 'Entertainment', 'description': 'Movie tickets', 'days_ago': 6, 'status': 'Completed'},
    {'amount': 800, 'category': 'Food', 'description': 'Grocery shopping', 'days_ago': 7, 'status': 'Completed'},
    {'amount': 200, 'category': 'Transport', 'description': 'Auto ride share', 'days_ago': 8, 'status': 'Pending'},
    
    # Mid-month expenses
    {'amount': 5000, 'category': 'Bills', 'description': 'Internet and phone bills', 'days_ago': 12, 'status': 'Completed'},
    {'amount': 1500, 'category': 'Education', 'description': 'Online course subscription', 'days_ago': 15, 'status': 'Completed'},
    {'amount': 600, 'category': 'Food', 'description': 'Dinner with friends', 'days_ago': 18, 'status': 'Completed'},
    {'amount': 2500, 'category': 'Shopping', 'description': 'Electronics', 'days_ago': 20, 'status': 'Completed'},
    {'amount': 400, 'category': 'Transport', 'description': 'Monthly car maintenance', 'days_ago': 22, 'status': 'Completed'},
    {'amount': 350, 'category': 'Entertainment', 'description': 'Video game purchase', 'days_ago': 24, 'status': 'Completed'},
    
    # Earlier expenses
    {'amount': 250, 'category': 'Food', 'description': 'Coffee and snacks', 'days_ago': 35, 'status': 'Completed'},
    {'amount': 1800, 'category': 'Bills', 'description': 'Rent', 'days_ago': 40, 'status': 'Completed'},
    {'amount': 500, 'category': 'Other', 'description': 'Miscellaneous', 'days_ago': 50, 'status': 'Completed'},
]

for data in expense_data:
    date = datetime.now() - timedelta(days=data['days_ago'])
    expense = Expense.objects.create(
        user=user,
        amount=Decimal(str(data['amount'])),
        category=data['category'],
        description=data['description'],
        date=date.date(),
        status=data['status']
    )
    print(f"✓ Added Expense: ₹{data['amount']} ({data['category']}) - {data['description']}")

# ============================================================================
# SAMPLE BUDGET DATA
# ============================================================================
print("\n" + "=" * 60)
print("Adding Budget Records")
print("=" * 60)

current_date = datetime.now()
budget_data = [
    {'category': 'Food', 'limit': 5000, 'month': current_date.month, 'year': current_date.year},
    {'category': 'Transport', 'limit': 2000, 'month': current_date.month, 'year': current_date.year},
    {'category': 'Bills', 'limit': 8000, 'month': current_date.month, 'year': current_date.year},
    {'category': 'Shopping', 'limit': 5000, 'month': current_date.month, 'year': current_date.year},
    {'category': 'Entertainment', 'limit': 2000, 'month': current_date.month, 'year': current_date.year},
    {'category': 'Education', 'limit': 3000, 'month': current_date.month, 'year': current_date.year},
]

for data in budget_data:
    budget = Budget.objects.create(
        user=user,
        category=data['category'],
        limit=Decimal(str(data['limit'])),
        month=data['month'],
        year=data['year']
    )
    print(f"✓ Added Budget: {data['category']} - ₹{data['limit']} for {data['month']}/{data['year']}")

# ============================================================================
# SAMPLE SAVINGS GOALS
# ============================================================================
print("\n" + "=" * 60)
print("Adding Savings Goals")
print("=" * 60)

savings_goals_data = [
    {
        'title': 'Emergency Fund',
        'description': 'Build 6 months of emergency savings',
        'target_amount': 300000,
        'current_amount': 75000,
        'deadline_days': 365
    },
    {
        'title': 'Vacation Fund',
        'description': 'Summer vacation to Goa',
        'target_amount': 100000,
        'current_amount': 35000,
        'deadline_days': 180
    },
    {
        'title': 'New Laptop',
        'description': 'Save for a MacBook Pro',
        'target_amount': 150000,
        'current_amount': 45000,
        'deadline_days': 270
    },
    {
        'title': 'Investment Portfolio',
        'description': 'Build long-term investment portfolio',
        'target_amount': 500000,
        'current_amount': 120000,
        'deadline_days': 730
    },
    {
        'title': 'Car Down Payment',
        'description': 'Save for car purchase',
        'target_amount': 200000,
        'current_amount': 80000,
        'deadline_days': 120
    },
]

for data in savings_goals_data:
    deadline = datetime.now() + timedelta(days=data['deadline_days'])
    goal = SavingsGoal.objects.create(
        user=user,
        title=data['title'],
        description=data['description'],
        target_amount=Decimal(str(data['target_amount'])),
        current_amount=Decimal(str(data['current_amount'])),
        deadline=deadline.date()
    )
    progress = (data['current_amount'] / data['target_amount']) * 100
    print(f"✓ Added Goal: {data['title']} - ₹{data['current_amount']}/₹{data['target_amount']} ({progress:.1f}%)")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 60)
print("Data Population Complete!")
print("=" * 60)

income_count = Income.objects.filter(user=user).count()
expense_count = Expense.objects.filter(user=user).count()
budget_count = Budget.objects.filter(user=user).count()
goal_count = SavingsGoal.objects.filter(user=user).count()

total_income = Income.objects.filter(user=user).aggregate(total=Sum('amount'))['total'] or 0
total_expenses = Expense.objects.filter(user=user).aggregate(total=Sum('amount'))['total'] or 0

print(f"\n📊 Summary for user '{user.username}':")
print(f"   • Income Records: {income_count}")
print(f"   • Expense Records: {expense_count}")
print(f"   • Budget Records: {budget_count}")
print(f"   • Savings Goals: {goal_count}")
print(f"\n💰 Financial Summary:")
print(f"   • Total Income: ₹{total_income:,.2f}")
print(f"   • Total Expenses: ₹{total_expenses:,.2f}")
print(f"   • Balance: ₹{(total_income - total_expenses):,.2f}")

print("\n🚀 Next Steps:")
print(f"   1. Login at http://127.0.0.1:8000/signin")
print(f"   2. Username: {user.username}")
print(f"   3. Password: testuser123")
print(f"   4. Go to http://127.0.0.1:8000/dashboard")
print(f"   5. View your financial data and charts!")

print("\n" + "=" * 60)
print("Happy Money Managing! 💵")
print("=" * 60)

# Import Sum for the script
from django.db.models import Sum
