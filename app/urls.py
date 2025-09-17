"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.contrib.auth import views as auth_views
from registration.views import OnboardingView, CustomLogoutView
from django.views.generic.base import RedirectView
from django.contrib.staticfiles.storage import staticfiles_storage

from . import views # Import views from the current app

urlpatterns = [
    path("admin/", admin.site.urls),
    path("favicon.ico", RedirectView.as_view(url=staticfiles_storage.url("img/logo.png"))),

    # Static pages
    path('', views.landing, name='landing'),
    path('terms', views.terms, name='terms'),
    path('privacy', views.privacy, name='privacy'),
    path('about_us', views.about_us, name='about_us'),
    
    # Registration / account management
    re_path(r'accounts/', include('registration.backends.simple.urls')),
    path('onboarding/', OnboardingView.as_view(), name='registration_onboarding'),
    re_path(r'logout', CustomLogoutView.as_view(), name='logout'), 
    path('accounts/delete', views.delete_account, name='delete_account'),

    # Profile pages
    path('profile/', include('userprofile.urls')),
]
