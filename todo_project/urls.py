from django.urls import path, include
from django.contrib import admin
from django.contrib.auth import views as auth_views
from tasks import views  # Poprawny import z aplikacji 'tasks'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/profile/', views.profile, name='profile'),  # Widok profilu
    path('', include('tasks.urls')),  # URL do aplikacji tasks
]
