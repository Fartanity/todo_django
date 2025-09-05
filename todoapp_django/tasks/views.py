from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm




def index(request):
    tasks = Task.objects.all()
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')  # reload the page after submitting

    context = {
        'tasks': tasks,
        'form': form
    }
    return render(request, 'tasks/list.html', context)


def toggle_completed(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.completed = not task.completed  # Toggle status
    task.save()
    return redirect('task-list')

from django.http import HttpResponse


def stripe_donation(request):
    # For now just a placeholder
    return HttpResponse("Stripe donation page (Sandbox)")


def payfast_donation(request):
    # For now just a placeholder
    return HttpResponse("PayFast donation page (Sandbox)")
