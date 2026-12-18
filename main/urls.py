from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.register, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('apps/', views.viewApp, name='apps'),
    path('apps/create/', views.createApp, name='createApp'),
    path('admin-panel/', views.adminPanel, name='adminPanel'),
    path('logout/', views.logout, name='logout'),
]