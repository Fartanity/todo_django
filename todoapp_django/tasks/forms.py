from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed', 'importance']
        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 3,
                'cols': 30,
                'placeholder': 'Enter task description...',
                'class': 'form-control'
            }),
            'importance': forms.Textarea(attrs={
                'rows': 2,
                'cols': 30,
                'placeholder': 'High, Medium, Low...',
                'class': 'form-control'
            }),
            'title': forms.TextInput(attrs={
                'placeholder': 'Task title',
                'class': 'form-control'
            }),
        }
