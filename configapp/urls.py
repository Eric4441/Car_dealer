from django.contrib import admin
from django.urls import path,include
from configapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index, name="home"),
    path('about/', about, name="about"),
    path('cars/', cars, name="cars"),
    path('cars/<int:pk>/', car_details, name="car_details"),
    path('cars/<int:pk>/download/', download_car_info, name="download_car_info"),
]





