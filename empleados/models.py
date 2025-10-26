from django.db import models

# Create your models here.
class Empleados(models.Model):
    # Django crea el 'id_empleado' (pk increments unique) automáticamente
    
    nombre_completo = models.CharField(max_length=150)
    puesto = models.CharField(max_length=50)
    telefono = models.CharField(max_length=15, blank=True, null=True) # blank/null para hacerlo opcional
    email = models.EmailField(max_length=100, unique=True) # unique=True para asegurar que no haya emails repetidos
    fecha_contratacion = models.DateField()
    direccion = models.CharField(max_length=255, blank=True, null=True) # blank/null para hacerlo opcional

    def __str__(self):
        # Esto es lo que verás en el panel de administrador
        return f'{self.nombre_completo} - {self.puesto}'