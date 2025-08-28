from django.urls import path
from . import views

app_name = 'encuesta'

urlpatterns = [
    path('', views.formulario, name='formulario'),  
    path('respuesta/', views.respuesta, name='respuesta'), 
    path('calculadora/', views.calculadora, name='calculadora'),
    path('cilindro/', views.cilindro, name='cilindro'),

]
