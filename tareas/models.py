from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Tarea(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tareas')
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    completada = models.BooleanField(default=False)
    importante = models.BooleanField(default=False)  # Nuevo campo
    fecha_creacion = models.DateTimeField(default=timezone.now)
    fecha_limite = models.DateField(null=True, blank=True)
    fecha_completada = models.DateTimeField(null=True, blank=True)  # Para saber cuándo se completó

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ['-importante', '-fecha_creacion']  # Primero importantes, luego más recientes