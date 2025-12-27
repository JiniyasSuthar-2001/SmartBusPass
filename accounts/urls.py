from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('recharge/', views.recharge, name='recharge'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('extend/<int:pass_id>/', views.extend_validity, name='extend_validity'),
    path('scan/', views.scan_pass, name='scan_pass'),
    path('logout/', views.user_logout, name='logout'),
]
