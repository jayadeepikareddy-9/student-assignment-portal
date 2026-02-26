from django.urls import path
from . import views

urlpatterns = [
    path('', views.register, name='home'),  # 👈 add this
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add/', views.add_assignment, name='add_assignment'),
    path('delete/<int:id>/', views.delete_assignment, name='delete'),
    path('logout/', views.user_logout, name='logout'),
]