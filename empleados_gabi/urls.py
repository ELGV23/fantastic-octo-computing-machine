from django.urls import path
from empleados_gabi.views import *
from django.contrib.auth.views import LoginView, LogoutView


urlpatterns = [
    
    
    path('', LoginView.as_view(template_name='login.html'), name='login'),
    
    path('home/', home , name='home'),
    
    
    #URL CRUD DEPARTAMENTO 
    path('departamento/crear/', CreateViewDepartamento.as_view(), name = 'crear_departamento'),
    
    
    ####NUEVA VISTA#####
    path('datos/empleados/', datos_empleados, name='datos_empleados'),
]



