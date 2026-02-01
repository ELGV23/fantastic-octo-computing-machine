from django.shortcuts import render, redirect
from django.views.generic import(
    CreateView,
    UpdateView,
    DeleteView,
    ListView,
    DateDetailView
)

from .models import *
from empleados_gabi.Formularios.empleado_forms import DepartamentoFrom

def home(request):
    contexto = {
        'mensaje': 'Bienvenido a mi gestión de empleados',
        'user': request.user    
    } 
    
    return render(request, 'index.html', contexto)

class CreateViewDepartamento(CreateView):
     model = Departamento 
     form_class = DepartamentoFrom
     template_name = 'departamento/crear_departamento.html'
     success_url = '/home'




