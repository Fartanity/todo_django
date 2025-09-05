from django.urls import path
from . import views

urlpatterns = [
    path('donate/', views.donate, name='donate'),

    # Stripe
    path('stripe/', views.stripe_donation, name='stripe-donation'),
    path('create-checkout-session/', views.create_checkout_session, name='create_checkout_session'),

    # PayFast
    path('payfast/', views.payfast_donation, name='payfast-donation'),

    # Result pages
    path('success/', views.success, name='success'),
    path('cancel/', views.cancel, name='cancel'),
    path('notify/', views.notify, name='notify'),
]
