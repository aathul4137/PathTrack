from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('nth-node/', views.find_nth_node, name='nth_node'),
    path('longest/', views.longest_node, name='longest'),
    path('shortest-between/', views.shortest_between, name='shortest_between'),
]