from django.urls import path
from .views import TaskListView, TaskCreateView, TaskUpdateView, TaskDeleteView, welcome_page

urlpatterns = [
    path('', welcome_page, name='welcome'),  # Strona powitalna
    path('add/', TaskCreateView.as_view(), name='task_add'),  # Dodawanie zadania
    path('<int:pk>/edit/', TaskUpdateView.as_view(), name='task_edit'),  # Edytowanie zadania
    path('<int:pk>/delete/', TaskDeleteView.as_view(), name='task_delete'),  # Usuwanie zadania
    path('tasks/', TaskListView.as_view(), name='task_list'),  # Lista zadań (po zalogowaniu)
]
