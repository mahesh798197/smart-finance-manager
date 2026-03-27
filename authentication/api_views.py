from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Q
from datetime import datetime, timedelta
from .models import Income, Expense, Budget, SavingsGoal
from .serializers import IncomeSerializer, ExpenseSerializer, BudgetSerializer, SavingsGoalSerializer
import json


class IncomeViewSet(viewsets.ModelViewSet):
    serializer_class = IncomeSerializer
    permission_classes = [IsAuthenticated]
    queryset = Income.objects.all()

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def monthly_summary(self, request):
        """Get monthly income summary"""
        month = int(request.query_params.get('month', datetime.now().month))
        year = int(request.query_params.get('year', datetime.now().year))

        income = Income.objects.filter(
            user=request.user,
            date__year=year,
            date__month=month
        ).aggregate(total=Sum('amount'))

        return Response({
            'month': month,
            'year': year,
            'total_income': float(income['total'] or 0)
        })

    @action(detail=False, methods=['get'])
    def yearly_summary(self, request):
        """Get yearly income summary"""
        year = int(request.query_params.get('year', datetime.now().year))

        income = Income.objects.filter(
            user=request.user,
            date__year=year
        ).aggregate(total=Sum('amount'))

        monthly_data = {}
        for month in range(1, 13):
            monthly_income = Income.objects.filter(
                user=request.user,
                date__year=year,
                date__month=month
            ).aggregate(total=Sum('amount'))
            monthly_data[month] = float(monthly_income['total'] or 0)

        return Response({
            'year': year,
            'total_income': float(income['total'] or 0),
            'monthly_breakdown': monthly_data
        })


class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]
    queryset = Expense.objects.all()

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def monthly_summary(self, request):
        """Get monthly expense summary"""
        month = int(request.query_params.get('month', datetime.now().month))
        year = int(request.query_params.get('year', datetime.now().year))

        expenses = Expense.objects.filter(
            user=request.user,
            date__year=year,
            date__month=month
        )

        total_expenses = expenses.aggregate(total=Sum('amount'))['total'] or 0

        # Category breakdown
        category_breakdown = {}
        for category in ['Food', 'Transport', 'Bills', 'Shopping', 'Entertainment', 'Education', 'Other']:
            amount = expenses.filter(category=category).aggregate(total=Sum('amount'))['total'] or 0
            category_breakdown[category] = float(amount)

        return Response({
            'month': month,
            'year': year,
            'total_expenses': float(total_expenses),
            'category_breakdown': category_breakdown
        })

    @action(detail=False, methods=['get'])
    def yearly_summary(self, request):
        """Get yearly expense summary"""
        year = int(request.query_params.get('year', datetime.now().year))

        expenses = Expense.objects.filter(
            user=request.user,
            date__year=year
        )

        total_expenses = expenses.aggregate(total=Sum('amount'))['total'] or 0

        # Monthly breakdown
        monthly_data = {}
        for month in range(1, 13):
            monthly_expenses = Expense.objects.filter(
                user=request.user,
                date__year=year,
                date__month=month
            ).aggregate(total=Sum('amount'))
            monthly_data[month] = float(monthly_expenses['total'] or 0)

        # Category breakdown (yearly)
        category_breakdown = {}
        for category in ['Food', 'Transport', 'Bills', 'Shopping', 'Entertainment', 'Education', 'Other']:
            amount = expenses.filter(category=category).aggregate(total=Sum('amount'))['total'] or 0
            category_breakdown[category] = float(amount)

        return Response({
            'year': year,
            'total_expenses': float(total_expenses),
            'monthly_breakdown': monthly_data,
            'category_breakdown': category_breakdown
        })

    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Get recent transactions"""
        limit = int(request.query_params.get('limit', 10))
        expenses = self.get_queryset()[:limit]
        serializer = self.get_serializer(expenses, many=True)
        return Response(serializer.data)


class BudgetViewSet(viewsets.ModelViewSet):
    serializer_class = BudgetSerializer
    permission_classes = [IsAuthenticated]
    queryset = Budget.objects.all()

    def get_queryset(self):
        return Budget.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def monthly_budgets(self, request):
        """Get budgets for a specific month"""
        month = int(request.query_params.get('month', datetime.now().month))
        year = int(request.query_params.get('year', datetime.now().year))

        budgets = self.get_queryset().filter(month=month, year=year)
        serializer = self.get_serializer(budgets, many=True)
        return Response(serializer.data)


class SavingsGoalViewSet(viewsets.ModelViewSet):
    serializer_class = SavingsGoalSerializer
    permission_classes = [IsAuthenticated]
    queryset = SavingsGoal.objects.all()

    def get_queryset(self):
        return SavingsGoal.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def active_goals(self, request):
        """Get active savings goals"""
        goals = self.get_queryset().filter(is_completed=False)
        serializer = self.get_serializer(goals, many=True)
        return Response(serializer.data)


class FinancialSummaryView:
    """Calculate overall financial summary"""

    @staticmethod
    def get_monthly_summary(user, month=None, year=None):
        if month is None:
            month = datetime.now().month
        if year is None:
            year = datetime.now().year

        income_data = Income.objects.filter(
            user=user,
            date__year=year,
            date__month=month
        ).aggregate(total=Sum('amount'))

        expense_data = Expense.objects.filter(
            user=user,
            date__year=year,
            date__month=month
        ).aggregate(total=Sum('amount'))

        total_income = float(income_data['total'] or 0)
        total_expenses = float(expense_data['total'] or 0)
        savings = total_income - total_expenses

        return {
            'month': month,
            'year': year,
            'total_income': total_income,
            'total_expenses': total_expenses,
            'savings': savings,
            'savings_percentage': (savings / total_income * 100) if total_income > 0 else 0
        }

    @staticmethod
    def get_yearly_summary(user, year=None):
        if year is None:
            year = datetime.now().year

        income_data = Income.objects.filter(
            user=user,
            date__year=year
        ).aggregate(total=Sum('amount'))

        expense_data = Expense.objects.filter(
            user=user,
            date__year=year
        ).aggregate(total=Sum('amount'))

        total_income = float(income_data['total'] or 0)
        total_expenses = float(expense_data['total'] or 0)
        savings = total_income - total_expenses

        return {
            'year': year,
            'total_income': total_income,
            'total_expenses': total_expenses,
            'savings': savings,
            'savings_percentage': (savings / total_income * 100) if total_income > 0 else 0
        }

    @staticmethod
    def get_balance(user):
        """Calculate current balance"""
        income_total = Income.objects.filter(user=user).aggregate(total=Sum('amount'))['total'] or 0
        expense_total = Expense.objects.filter(user=user).aggregate(total=Sum('amount'))['total'] or 0
        return float(income_total - expense_total)

    @staticmethod
    def get_spending_insights(user, month=None, year=None):
        """Provide spending insights"""
        if month is None:
            month = datetime.now().month
        if year is None:
            year = datetime.now().year

        summary = FinancialSummaryView.get_monthly_summary(user, month, year)
        insights = []

        # Food spending check
        food_expenses = Expense.objects.filter(
            user=user,
            category='Food',
            date__year=year,
            date__month=month
        ).aggregate(total=Sum('amount'))['total'] or 0

        if summary['total_income'] > 0:
            food_percentage = (float(food_expenses) / summary['total_income']) * 100
            if food_percentage > 30:
                insights.append({
                    'type': 'warning',
                    'message': f'You spent {food_percentage:.1f}% of income on food. Consider reducing dining expenses.'
                })

        # Savings rate check
        if summary['savings_percentage'] < 20:
            insights.append({
                'type': 'warning',
                'message': f'Your savings rate is {summary["savings_percentage"]:.1f}%. Try saving at least 20% of your income.'
            })
        else:
            insights.append({
                'type': 'success',
                'message': f'Great! You saved {summary["savings_percentage"]:.1f}% this month.'
            })

        # Budget exceeded check
        budgets = Budget.objects.filter(user=user, month=month, year=year)
        for budget in budgets:
            if budget.spent > budget.limit:
                insights.append({
                    'type': 'error',
                    'message': f'Budget exceeded for {budget.category}: ₹{budget.spent} / ₹{budget.limit}'
                })

        return insights