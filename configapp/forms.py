from django.contrib import admin
from django.urls import path,include
from configapp.views import *
urlpatterns = [

    path('',cars, name="home"),
    path('add_salon',add_salon, name="add_salon"),
]





