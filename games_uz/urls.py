from django.urls import path 
from .views import jumper,runner,pubg,fifa,block 
urlpatterns = [
    path('runner',runner),
    path('jumper',jumper),
    path('pubg',pubg),
    path('fifa',fifa),
    path('block',block),
]