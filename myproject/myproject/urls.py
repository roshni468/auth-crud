"""
URL configuration for myproject project.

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
from django.urls import path
from myproject.views import*

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signin/', signin_page, name="signin_page"),
    path('', login_page, name="login_page"),
    path('home_page/', home_page, name="home_page"),
    path('change_pass/', change_pass, name='change_pass'),
    path('log_out/', log_out, name='log_out'),
    path('add_company/', add_company, name='add_company'),
    path('company_list/', company_list, name='company_list'),
    path('edit_company/<int:company_id>/', edit_company, name='edit_company'),
    path('companies/<int:company_id>/delete/', delete_company, name='delete_company'),

]
