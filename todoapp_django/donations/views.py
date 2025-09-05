from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
import uuid
import stripe

# STRIPE API KEYS (use test keys)
stripe.api_key = "your_stripe_secret_key"
STRIPE_PUBLISHABLE_KEY = "your_stripe_publishable_key"

# -----------------
# Donation Home
# -----------------
def donate(request):
    """General donation entry page (optional)"""
    return render(request, "donations/donate.html", {"STRIPE_PUBLISHABLE_KEY": STRIPE_PUBLISHABLE_KEY})


# -----------------
# STRIPE DONATION
# -----------------
def stripe_donation(request):
    """Simple Stripe donation form"""
    if request.method == "POST":
        amount = int(request.POST.get("amount")) * 100  # cents
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{
                "price_data": {
                    "currency": "usd",
                    "product_data": {"name": "Donation"},
                    "unit_amount": amount,
                },
                "quantity": 1,
            }],
            mode="payment",
            success_url="http://127.0.0.1:8000/donations/success/",
            cancel_url="http://127.0.0.1:8000/donations/cancel/",
        )
        return redirect(session.url, code=303)
    return render(request, "donations/stripe_donate.html")


def create_checkout_session(request):
    """AJAX-based donation (used by donate.html with JS)"""
    if request.method == "POST":
        amount = int(request.POST.get("amount")) * 100
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{
                "price_data": {
                    "currency": "usd",
                    "product_data": {"name": "Donation"},
                    "unit_amount": amount,
                },
                "quantity": 1,
            }],
            mode="payment",
            success_url="http://127.0.0.1:8000/donations/success/",
            cancel_url="http://127.0.0.1:8000/donations/cancel/",
        )
        return JsonResponse({"id": session.id})


# -----------------
# PAYFAST DONATION
# -----------------
def payfast_donation(request):
    if request.method == "POST":
        amount = request.POST.get("amount")

        payfast_url = "https://sandbox.payfast.co.za/eng/process"
        data = {
            "merchant_id": "10000100",   # Sandbox merchant ID
            "merchant_key": "46f0cd694581a",  # Sandbox key
            "return_url": "http://127.0.0.1:8000/donations/success/",
            "cancel_url": "http://127.0.0.1:8000/donations/cancel/",
            "notify_url": "http://127.0.0.1:8000/donations/notify/",
            "amount": amount,
            "item_name": f"Donation-{uuid.uuid4().hex[:6]}",
        }
        return render(request, "donations/payfast_redirect.html", {"data": data, "payfast_url": payfast_url})

    return render(request, "donations/payfast_donate.html")


# -----------------
# COMMON PAGES
# -----------------
def success(request):
    return render(request, "donations/success.html")

def cancel(request):
    return render(request, "donations/cancel.html")

def notify(request):
    print("Payment Notification:", request.POST)
    return HttpResponse("OK")
