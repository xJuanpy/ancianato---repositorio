from django.contrib import admin
from .models import Paciente, Familiar, Medico, Tratamiento, Actividad, Visita

# Personalización de encabezados del panel admin
admin.site.site_header = "Administración Hogar Sereno"
admin.site.site_title = "Panel de Administración"
admin.site.index_title = "Bienvenido al Sistema de Gestión del Ancianato"

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'edad']
    search_fields = ['nombre']

@admin.register(Familiar)
class FamiliarAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'relacion', 'paciente']
    search_fields = ['nombre', 'relacion', 'paciente__nombre']

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'especialidad']
    search_fields = ['nombre', 'especialidad']

@admin.register(Tratamiento)
class TratamientoAdmin(admin.ModelAdmin):
    list_display = ['id', 'paciente', 'medico', 'fecha_inicio', 'fecha_fin']
    search_fields = ['paciente__nombre', 'medico__nombre', 'descripcion']

@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre_actividad', 'fecha', 'paciente']
    search_fields = ['nombre_actividad', 'paciente__nombre']

@admin.register(Visita)
class VisitaAdmin(admin.ModelAdmin):
    list_display = ['id', 'familiar', 'paciente', 'fecha']
    search_fields = ['familiar__nombre', 'paciente__nombre']


