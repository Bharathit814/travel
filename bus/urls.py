from django.urls import path
from train.views import *
app_name='bus'

urlpatterns = [
    path('listoftrains/',listoftrains,name='listoftrains'),
]