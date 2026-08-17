from django.urls import path 
from .views import Geography,Gold,Heart,Cuisine,Museum
urlpatterns = [
    path('Gold',),
    path('Geography',Geography),
    path('heart',Heart),
    path('Food',Cuisine),
    path('Mesuem',Museum),

]