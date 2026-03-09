from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Tarea
from .forms import TareaForm
from .forms import RegistroForm
from django.contrib.auth import login


@login_required
def lista_tareas(request):
    # Obtener el filtro de la URL
    filtro = request.GET.get('filtro', 'todas')
    
    # Base query
    tareas = Tarea.objects.filter(usuario=request.user)
    
    # Aplicar filtros
    if filtro == 'completadas':
        tareas = tareas.filter(completada=True)
    elif filtro == 'pendientes':
        tareas = tareas.filter(completada=False)
    elif filtro == 'importantes':
        tareas = tareas.filter(importante=True)
    elif filtro == 'vencidas':
        tareas = tareas.filter(
            completada=False, 
            fecha_limite__lt=timezone.now().date()
        )
    
    # Contadores para el menú
    conteo = {
        'todas': Tarea.objects.filter(usuario=request.user).count(),
        'completadas': Tarea.objects.filter(usuario=request.user, completada=True).count(),
        'pendientes': Tarea.objects.filter(usuario=request.user, completada=False).count(),
        'importantes': Tarea.objects.filter(usuario=request.user, importante=True).count(),
        'vencidas': Tarea.objects.filter(
            usuario=request.user, 
            completada=False, 
            fecha_limite__lt=timezone.now().date()
        ).count(),
    }
    
    return render(request, 'lista_tareas.html', {
        'tareas': tareas,
        'filtro_actual': filtro,
        'conteo': conteo
    })

@login_required
def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            tarea = form.save(commit=False)
            tarea.usuario = request.user
            tarea.save()
            messages.success(request, '✨ Tarea creada exitosamente.')
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    return render(request, 'tarea_form.html', {
        'form': form, 
        'accion': 'Crear',
        'titulo': 'Nueva Tarea'
    })

@login_required
def editar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, usuario=request.user)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            messages.success(request, '📝 Tarea actualizada exitosamente.')
            return redirect('lista_tareas')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'tarea_form.html', {
        'form': form, 
        'accion': 'Editar',
        'titulo': 'Editar Tarea'
    })

@login_required
def eliminar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, usuario=request.user)
    if request.method == 'POST':
        tarea.delete()
        messages.success(request, '🗑️ Tarea eliminada exitosamente.')
        return redirect('lista_tareas')
    return render(request, 'confirmar_eliminar.html', {'tarea': tarea})

@login_required
def completar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, usuario=request.user)
    tarea.completada = not tarea.completada
    if tarea.completada:
        tarea.fecha_completada = timezone.now()
    else:
        tarea.fecha_completada = None
    tarea.save()
    
    if tarea.completada:
        messages.success(request, f'✅ ¡Buen trabajo! Completaste: {tarea.titulo}')
    else:
        messages.info(request, f'↩️ Tarea reactivada: {tarea.titulo}')
    
    return redirect('lista_tareas')

@login_required
def toggle_importante(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, usuario=request.user)
    tarea.importante = not tarea.importante
    tarea.save()
    
    if tarea.importante:
        messages.success(request, f'⭐ Marcada como importante: {tarea.titulo}')
    else:
        messages.info(request, f'⭐ Importancia removida: {tarea.titulo}')
    
    return redirect('lista_tareas')

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Inicia sesión automáticamente después del registro
            messages.success(request, f'✨ ¡Bienvenido {user.username}! Tu cuenta ha sido creada exitosamente.')
            return redirect('lista_tareas')
    else:
        form = RegistroForm()
    
    return render(request, 'registro.html', {'form': form})