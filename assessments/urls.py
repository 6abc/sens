from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('new/', views.new_submission, name='new_submission'),
    path('submission_list/', views.submission_list, name='submission_list'),
    path('submission/<int:submission_id>/', views.view_submission, name='view_submission'),
]
