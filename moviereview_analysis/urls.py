"""
URL configuration for moviereview_analysis project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path
from movieapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('register/',views.register),
    path('login/',views.login),
    path('adminHome/',views.adminHome),
    path('userHome/',views.userHome),
    path('add_movie/',views.add_movie),
    path('view_movie/',views.view_movie),
    path('view_movie_user/',views.view_movie_user),
    path('details/',views.detail),
    path('details_admin/',views.detail_admin),
    path('add_review/',views.addreview),

]
