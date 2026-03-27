from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from . import api_views

# API Router
router = DefaultRouter()
router.register(r'api/income', api_views.IncomeViewSet, basename='income')
router.register(r'api/expense', api_views.ExpenseViewSet, basename='expense')
router.register(r'api/budget', api_views.BudgetViewSet, basename='budget')
router.register(r'api/savings-goal', api_views.SavingsGoalViewSet, basename='savings-goal')

urlpatterns = [
    path('', views.home, name='home'),
    path('signup', views.signup, name='signup'),
    path('signin', views.signin, name='signin'),
    path('signout', views.signout, name='signout'),
    path('activate/<uidb64>/<token>/', views.activate, name='activate'),
    path('dashboard', views.dashboard, name='dashboard'),
    
    # API routes
    path('', include(router.urls)),
]