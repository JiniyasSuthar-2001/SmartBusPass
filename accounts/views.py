from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import BusPass, Transaction
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages


# ----------------------------
# USER AUTHENTICATION
# ----------------------------
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'accounts/login.html')


@login_required
def user_logout(request):
    logout(request)
    return redirect('login')


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        # Create BusPass with 30-day validity
        BusPass.objects.create(user=user, valid_until=timezone.now() + timedelta(days=30))
        messages.success(request, "Registration successful! Please login.")
        return redirect('login')
    return render(request, 'accounts/register.html')


# ----------------------------
# USER DASHBOARD
# ----------------------------
@login_required
def dashboard(request):
    bus_pass = get_object_or_404(BusPass, user=request.user)
    transactions = Transaction.objects.filter(bus_pass=bus_pass).order_by('-timestamp')
    today = timezone.now().date()
    return render(request, 'accounts/dashboard.html', {
        'bus_pass': bus_pass,
        'transactions': transactions,
        'today': today
    })


# ----------------------------
# ADMIN DASHBOARD
# ----------------------------
@staff_member_required
def admin_dashboard(request):
    users = BusPass.objects.all()
    transactions = Transaction.objects.all().order_by('-timestamp')
    return render(request, 'accounts/admin_dashboard.html', {
        'users': users,
        'transactions': transactions
    })


# ----------------------------
# RECHARGE / EXTEND VALIDITY
# ----------------------------
@login_required
def recharge(request):
    bus_pass = get_object_or_404(BusPass, user=request.user)
    if request.method == "POST":
        amount = float(request.POST.get('amount', 0))
        if amount > 0:
            # Simulate payment success
            bus_pass.balance += amount
            bus_pass.save()

            # Record transaction
            Transaction.objects.create(
                bus_pass=bus_pass,
                amount=amount,
                description="Recharge"
            )
            messages.success(request, f"Recharge successful! ₹{amount} added.")
            return redirect('dashboard')
        else:
            messages.error(request, "Enter a valid amount.")
    return render(request, 'accounts/recharge.html', {'balance': bus_pass.balance})


@login_required
@staff_member_required
def extend_validity(request, pass_id):
    bus_pass = get_object_or_404(BusPass, id=pass_id)
    bus_pass.valid_until += timedelta(days=30)
    bus_pass.save()

    # Record admin transaction
    Transaction.objects.create(
        bus_pass=bus_pass,
        amount=0,
        description="Validity Extended by Admin"
    )
    messages.success(request, f"Validity extended for {bus_pass.user.username}")
    return redirect('admin_dashboard')


# ----------------------------
# QR SCAN
# ----------------------------
@login_required
def scan_pass(request):
    return render(request, 'accounts/scan_pass.html')


# ----------------------------
# QR CHECK ENDPOINT
# ----------------------------
@csrf_exempt
def check_pass(request, user_id):
    try:
        bus_pass = get_object_or_404(BusPass, user__id=user_id)
        today = timezone.now().date()
        status = "Valid" if bus_pass.valid_until.date() >= today else "Expired"

        return JsonResponse({
            "status": status,
            "balance": bus_pass.balance,
            "valid_until": bus_pass.valid_until
        })
    except:
        return JsonResponse({"status": "Invalid QR"})
