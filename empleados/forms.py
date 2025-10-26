# empleados/forms.py

from django import forms
from .models import Empleados

class EmpleadosForm(forms.ModelForm):
  class Meta:
    model = Empleados
    
    # Incluimos todos los campos de tu modelo
    fields = [
      'nombre_completo', 
      'puesto', 
      'telefono', 
      'email', 
      'fecha_contratacion', 
      'direccion'
    ]
    
    # (Opcional) Esto agrega widgets para que se vea bien en Bootstrap
    # y ponga un calendario para la fecha.
    widgets = {
      'nombre_completo': forms.TextInput(attrs={'class': 'form-control'}),
      'puesto': forms.TextInput(attrs={'class': 'form-control'}),
      'telefono': forms.TextInput(attrs={'class': 'form-control'}),
      'email': forms.EmailInput(attrs={'class': 'form-control'}),
      'fecha_contratacion': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
      'direccion': forms.TextInput(attrs={'class': 'form-control'}),
    }