from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.lista_tarefas, name='lista_tarefas'),
]
