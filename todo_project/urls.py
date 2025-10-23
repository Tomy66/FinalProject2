from django.urls import path, include
from django.contrib import admin
from django.contrib.auth import views as auth_views
from tasks import views  # Poprawny import z aplikacji 'tasks'

urlpatterns = [
    path('admin/', admin.site.urls),  # Panel admina
    path('login/', auth_views.LoginView.as_view(), name='login'),  # Logowanie
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),  # Wylogowanie
    path('accounts/', include('django.contrib.auth.urls')),  # Wbudowane URL-e logowania, rejestracji itp.
    path('accounts/profile/', views.profile, name='profile'),  # Strona profilu użytkownika
    path('', include('tasks.urls')),  # URL do aplikacji tasks
]
