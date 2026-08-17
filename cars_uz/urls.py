from django.urls import path 
from .views import Matiz,Damas,Malibu,Cobalt,Tico 
urlpatterns = [
    path('Damas',Damas),
    path('Matiz',Matiz),
    path('Cobalt',Cobalt),
    path('Tico',Tico),
    path('Maibu',Malibu),
]