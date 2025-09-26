from django.shortcuts import render
from .forms import EstudianteForm

def registro_estudiante(request):
    # Mostramos el formulario pero no guardamos (por requisito)
    form = EstudianteForm()
    return render(request, 'estudiantes/registro.html', {'form': form})
