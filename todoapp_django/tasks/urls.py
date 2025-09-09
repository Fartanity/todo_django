from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='task-list'),
    path('toggle/<int:pk>/', views.toggle_completed, name='toggle-completed'),

    # Authentication
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Donation (placeholders)
    path('donate/stripe/', views.stripe_donation, name='stripe-donation'),
    path('donate/payfast/', views.payfast_donation, name='payfast-donation'),
]
