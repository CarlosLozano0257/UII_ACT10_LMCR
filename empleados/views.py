from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.urls import reverse

from .models import Empleados
from .forms import EmpleadosForm


# Create your views here.
def index(request):
  return render(request, 'empleados/index.html', {
    'empleados': Empleados.objects.all()
  })


def view_empleado(request, id):
  # Esta función sigue la lógica original de solo redirigir.
  # La vista de detalles se maneja en el 'index.html' con un modal.
  return HttpResponseRedirect(reverse('index'))


def add(request):
  if request.method == 'POST':
    form = EmpleadosForm(request.POST)
    if form.is_valid():
      # Usamos form.save() que es más limpio
      form.save()
      return render(request, 'empleados/add.html', {
        'form': EmpleadosForm(), # Formulario limpio para agregar otro
        'success': True
      })
    else:
      # Si el formulario no es válido, muéstralo de nuevo con los errores
      return render(request, 'empleados/add.html', {
        'form': form
      })
  
  # Si es GET, solo muestra el formulario vacío
  return render(request, 'empleados/add.html', {
    'form': EmpleadosForm()
  })


def edit(request, id):
  # Usamos get_object_or_404 para más seguridad
  empleado = get_object_or_404(Empleados, pk=id)
  
  if request.method == 'POST':
    form = EmpleadosForm(request.POST, instance=empleado)
    if form.is_valid():
      form.save()
      return render(request, 'empleados/edit.html', {
        'form': form,
        'success': True,
        'empleado_id': id # Pasamos el id de vuelta
      })
  else:
    # Si es GET, muestra el formulario con los datos del empleado
    form = EmpleadosForm(instance=empleado)
    
  return render(request, 'empleados/edit.html', {
    'form': form,
    'empleado_id': id # Para el action del formulario
  })


def delete(request, id):
  if request.method == 'POST':
    empleado = get_object_or_404(Empleados, pk=id)
    empleado.delete()
  # Redirige a la página principal después de borrar
  return HttpResponseRedirect(reverse('index'))