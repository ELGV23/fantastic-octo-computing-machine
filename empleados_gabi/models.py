from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Departamento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    
    def __str__(self):
        return self.nombre
    
    
class Empleados(models.Model):
    User = models.ForeignKey(User, on_delete=models.CASCADE)
    puesto = models.CharField(max_length=100)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)
    fecha_inicio = models.DateTimeField(auto_now_add=True)
    foto_perfil = models.ImageField(upload_to='fotos_perfil/', null=True, blank=True)
    

    
    
    