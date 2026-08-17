from django.urls import path 

from .views import France,England,Brazil,Chile,Gana
urlpatterns = [
    path('Chile',Chile),
    path('France',France),
    path('Gana',Gana),
    path('England',England),
    path('Brazil',Brazil),
]
