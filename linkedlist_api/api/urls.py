from django.urls import path
from .views import register_page,login
urlpatterns = [
   path('register/',register_page),
   path('login/',login),
 
]