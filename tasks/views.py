from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Task
from django.contrib.auth.mixins import LoginRequiredMixin

class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'tasks/task_list.html'  # Używany szablon
    context_object_name = 'tasks'

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    template_name = 'tasks/task_form.html'  # Formularz dodawania zadania
    fields = ['title', 'description', 'due_date', 'priority']  # Pola do formularza

    # Przypisanie aktualnie zalogowanego użytkownika do pola 'owner'
    def form_valid(self, form):
        form.instance.owner = self.request.user  # Przypisujemy użytkownika jako właściciela zadania
        return super().form_valid(form)

    success_url = reverse_lazy('task_list')  # Po udanym dodaniu przekierowanie do listy zadań

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    template_name = 'tasks/task_form.html'  # Formularz edytowania zadania
    fields = ['title', 'description', 'due_date', 'priority', 'category']  # Pola do formularza
    success_url = reverse_lazy('task_list')  # Po udanym edytowaniu przekierowanie do listy zadań

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'tasks/task_confirm_delete.html'  # Potwierdzenie usunięcia zadania
    success_url = reverse_lazy('task_list')  # Po usunięciu przekierowanie do listy zadań

# Widok powitalny na stronie głównej
def welcome_page(request):
    return render(request, 'tasks/welcome.html')  # Wyświetla stronę powitalną

@login_required
def profile(request):
    """
    Widok profilu użytkownika.
    Pokazuje dane użytkownika po zalogowaniu.
    """
    return render(request, 'profile.html')
