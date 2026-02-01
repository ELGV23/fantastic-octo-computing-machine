from django.urls import path
from empleados_gabi.views import *

urlpatterns = [
    
    path('home/', home , name='home'),
    
    
    #URL CRUD DEPARTAMENTO 
    path('departamento/crear/', CreateViewDepartamento.as_view(), name = 'crear_departamento'),
]
