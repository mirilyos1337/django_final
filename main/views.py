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
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def tasks_api(request):
    if request.method == "GET":
        tasks = Task.objects.all().order_by("-created_at")
        data = []
        for t in tasks:
            data.append({
                "id": t.id,
                "title": t.title,
                "is_done": t.is_done,
                "category": t.category.name if t.category else None,
                "created_at": t.created_at.isoformat(),
            })
        return JsonResponse(data, safe=False)

    if request.method == "POST":
        body = json.loads(request.body.decode("utf-8"))
        title = body.get("title", "").strip()
        if not title:
            return JsonResponse({"error": "title is required"}, status=400)

        task = Task.objects.create(title=title)
        return JsonResponse({"id": task.id, "title": task.title, "is_done": task.is_done}, status=201)

    return JsonResponse({"error": "Method not allowed"}, status=405)

