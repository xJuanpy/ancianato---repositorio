# gestion/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('registro/', views.registro, name='registro'),
    #path('login/', views.login_view, name='login'),
    #path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('pacientes/', views.crud_pacientes, name='pacientes'),
    path('pacientes/crear/', views.paciente_crear, name='paciente_crear'),
    path('pacientes/editar/<int:pk>/', views.paciente_editar, name='paciente_editar'),
    path('pacientes/eliminar/<int:pk>/', views.paciente_eliminar, name='paciente_eliminar'),

    path('familiares/', views.crud_familiares, name='familiares'),
    path('familiares/crear/', views.familiar_crear, name='familiar_crear'),
    path('familiares/editar/<int:pk>/', views.familiar_editar, name='familiar_editar'),
    path('familiares/eliminar/<int:pk>/', views.familiar_eliminar, name='familiar_eliminar'),

    path('medicos/', views.crud_medicos, name='medicos'),
    path('medicos/crear/', views.medico_crear, name='medico_crear'),
    path('medicos/editar/<int:pk>/', views.medico_editar, name='medico_editar'),
    path('medicos/eliminar/<int:pk>/', views.medico_eliminar, name='medico_eliminar'),

    path('historial/', views.crud_historial, name='historial'),
    path('historial/crear/', views.historial_crear, name='historial_crear'),
    path('historial/editar/<int:pk>/', views.historial_editar, name='historial_editar'),
    path('historial/eliminar/<int:pk>/', views.historial_eliminar, name='historial_eliminar'),
]
