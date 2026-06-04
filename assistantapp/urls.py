from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('upload/', views.upload_resume, name='upload'),
    path('chat/<int:resume_id>/', views.chat_resume, name='chat_resume'),
    path('jobs/<int:resume_id>/', views.job_recommendation, name='jobs'),
]