from django.urls import path
from .views import *

urlpatterns = [
    path('home/', homepage),
    path('about/', aboutpage),
    path('service/', servicepage),
    path('add/', addingpage),
    path('list/', listpage),
    path('delete/<int:id>/', delete_player, name = 'player_delete'),
    path('update/<int:id>/', update_player, name = 'player_update'),


]


