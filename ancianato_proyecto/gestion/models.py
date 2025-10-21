from django.db import models
from django.contrib.auth.models import User

class Paciente(models.Model):
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    diagnostico = models.TextField()
    historia_clinica = models.TextField()

    def __str__(self):
        return self.nombre

class Familiar(models.Model):
    nombre = models.CharField(max_length=100)
    relacion = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} ({self.relacion})"

class Medico(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} - {self.especialidad}"

class Tratamiento(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    medico = models.ForeignKey(Medico, on_delete=models.SET_NULL, null=True)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Tratamiento de {self.paciente.nombre} por {self.medico.nombre if self.medico else 'Sin médico'}"

class Actividad(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    nombre_actividad = models.CharField(max_length=100)
    fecha = models.DateField()

    def __str__(self):
        return f"{self.nombre_actividad} - {self.paciente.nombre}"

class Visita(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    familiar = models.ForeignKey(Familiar, on_delete=models.CASCADE)
    fecha = models.DateField()
    observaciones = models.TextField()

    def __str__(self):
        return f"Visita de {self.familiar.nombre} a {self.paciente.nombre} el {self.fecha}"
