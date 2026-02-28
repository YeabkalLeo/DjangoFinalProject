from django.urls import path
from .views import question_list, question_detail, create_question
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', question_list, name='question_list'),
    path('question/<int:question_id>/', question_detail, name='question_detail'),
    path('create/', create_question, name='create_question'),
  path('login/', auth_views.LoginView.as_view(template_name='forum/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
]