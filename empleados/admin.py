from django.contrib import admin
from .models import Empleados  # 1. Importamos el modelo Empleados

# Register your models here.
admin.site.register(Empleados) # 2. Registramos el modelo Empleados