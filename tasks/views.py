from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView
from .models import Task

class TaskListView(ListView):
    model = Task
    template_name = 'tasks/task_list.html'  # Używany szablon
    context_object_name = 'tasks'

@login_required
def profile(request):
    """
    Widok profilu użytkownika.
    Pokazuje dane użytkownika po zalogowaniu.
    """
    return render(request, 'profile.html')
