from django import forms 
from empleados_gabi.models import Departamento

class DepartamentoFrom(forms.ModelForm):
    class Meta:
        model = Departamento
        fields = "__all__"
        
        
        labels = {
            'nombre': 'Nombre del Departamento',
            'descripcion': 'Descripcion del Departamento',
            
        }
        widgets ={
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.TextInput(attrs={'class': 'form'}),
        }