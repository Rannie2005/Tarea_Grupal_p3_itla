from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.shortcuts import redirect
from tareas import views as tareas_views  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('login'), name='home'),
    path('tareas/', include('tareas.urls')),
    path('login/', auth_views.LoginView.as_view(
        template_name='login.html',
        next_page='lista_tareas'
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(
        next_page='login'
    ), name='logout'),
    path('registro/', tareas_views.registro, name='registro'),  # Nueva ruta de registro
]