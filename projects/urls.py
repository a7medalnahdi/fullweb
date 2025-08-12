# real_estate_site/projects/urls.py

from django.urls import path
from . import views

app_name = 'projects' # <== تأكد أن هذا السطر موجود وصحيح

urlpatterns = [
    path('', views.project_list, name='list'),
    path('<int:pk>/', views.project_detail, name='detail'),
    path('submit_inquiry/', views.submit_inquiry, name='submit_inquiry'), # <== تأكد أن هذا السطر موجود وصحيح
]