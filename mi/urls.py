from django.urls import path
from mi.views import *
app_name='everything'
urlpatterns=[
    path('captain/',captain,name='captain'),
    path('wisecaptain/',wisecaptain,name='wisecaptain'),
]