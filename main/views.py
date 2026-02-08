from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm


def home(request):
    filter_mode = request.GET.get("filter", "all")

    if filter_mode == "active":
        tasks = Task.objects.filter(is_done=False).order_by("-created_at")
    elif filter_mode == "done":
        tasks = Task.objects.filter(is_done=True).order_by("-created_at")
    else:
        tasks = Task.objects.all().order_by("-created_at")

    form = TaskForm()

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")

    return render(request, "main/home.html", {"tasks": tasks, "form": form})


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect("home")


def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_done = not task.is_done
    task.save()
    return redirect("home")

