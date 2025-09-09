from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Task
from .forms import TaskForm
from django.http import HttpResponse


def register_view(request):
    if request.user.is_authenticated:
        return redirect('task-list')

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created and logged in.")
            return redirect("task-list")
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = UserCreationForm()
    return render(request, "tasks/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('task-list')

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('task-list')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, "tasks/login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


@login_required
def index(request):
    tasks = Task.objects.filter(user=request.user)  # only show user's tasks
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user   # attach current user
            task.save()
            return redirect('task-list')  # reload page after saving

    context = {
        'tasks': tasks,
        'form': form
    }
    return render(request, 'tasks/list.html', context)


@login_required
def toggle_completed(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)  # secure: only own tasks
    task.completed = not task.completed
    task.save()
    return redirect('task-list')


# ---------- DONATIONS (placeholders) ----------
def stripe_donation(request):
    return HttpResponse("Stripe donation page (Sandbox)")


def payfast_donation(request):
    return HttpResponse("PayFast donation page (Sandbox)")
