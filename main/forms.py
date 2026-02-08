from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "category"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Enter a task..."}),
        }
