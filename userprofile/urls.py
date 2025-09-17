from django.urls import path
from userprofile import views

urlpatterns = [
    path('overview/', views.profile_overview, name='profile_overview'),
    path("edit/basic-info/", views.edit_basic_info, name="edit_basic_info")
]
