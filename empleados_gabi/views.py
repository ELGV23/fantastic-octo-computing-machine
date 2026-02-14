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

#LOGIN REQUIRED
from django.contrib.auth.mixins import LoginRequiredMixin #para class
from django.contrib.auth.decorators import login_required #para funciones

@login_required(login_url='/')
def home(request):
    contexto = {
        'mensaje': 'Bienvenido a mi gestión de empleados',
        'user': request.user    
    } 
    
    return render(request, 'index.html', contexto)


########    CRUD DEPARTAMENTO #########

class CreateViewDepartamento(LoginRequiredMixin, CreateView):
     model = Departamento 
     form_class = DepartamentoFrom
     template_name = 'departamento/crear_departamento.html'
     success_url = '/home'
     
     login_url = '/'
     

@login_required(login_url='/')
def datos_empleados(request):
    empleados = Empleados.objects.all()
    contexto = {
        'empleados' : empleados
    }
    return render(request, 'datos_empleados.html', contexto)



