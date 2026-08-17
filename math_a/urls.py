from django.urls import path 
from .views import geometry,sin,cos,tg,ctg

urlpatterns = [
    path('geo',geometry),
    path('sin',sin),
    path('cos',cos),
    path('tg',tg),
    path('ctg',ctg),
]