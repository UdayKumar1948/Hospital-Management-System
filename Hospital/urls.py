"""
URL configuration for Hospital project.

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
from django.urls import path, include
from Depth import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Depth.urls', namespace='Depth')),
    path('logout/', views.logout, name='logout'),
    # path('', views.home, name='home'),
    # path('doctors/', views.Doctor, name='Doctor'),
    # path('appointment/', views.appointment, name='appointment'),
    # path('dashboard/', views.dashboard, name='dashboard'),
    # path('payment/', views.payment, name='payment'),
    # path('services/', views.Service, name='Service'),
    # path('patient/', views.Patient, name='patient'),
    # path('contact/', views.contact, name=' Contact'),
    # path('dashboard/', views.dashboard, name='dashboard'),
    # path('Appointments/payment/dashboard', views.payment, name='payment'),
    # path('payment/', views.payment, name='payment'),
    # path("payment/dashboard/", views.dashboard, name="dashboard"),
    # path('log/', views.log, name='log'),

  

]
 
    
 

 