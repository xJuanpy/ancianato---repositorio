from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Paciente
from .forms import PacienteForm

@login_required
def crud_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'gestion/crud_pacientes.html', {'pacientes': pacientes})

@login_required
def paciente_crear(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pacientes')
    else:
        form = PacienteForm()
    return render(request, 'gestion/paciente_form.html', {'form': form, 'accion': 'Crear'})

@login_required
def paciente_editar(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            return redirect('pacientes')
    else:
        form = PacienteForm(instance=paciente)
    return render(request, 'gestion/paciente_form.html', {'form': form, 'accion': 'Editar'})

@login_required
def paciente_eliminar(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    if request.method == 'POST':
        paciente.delete()
        return redirect('pacientes')
    return render(request, 'gestion/paciente_confirmar_eliminar.html', {'paciente': paciente})


from .models import Familiar
from .forms import FamiliarForm

@login_required
def crud_familiares(request):
    familiares = Familiar.objects.all()
    return render(request, 'gestion/crud_familiares.html', {'familiares': familiares})

@login_required
def familiar_crear(request):
    if request.method == 'POST':
        form = FamiliarForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('familiares')
    else:
        form = FamiliarForm()
    return render(request, 'gestion/familiar_form.html', {'form': form, 'accion': 'Crear'})

@login_required
def familiar_editar(request, pk):
    familiar = get_object_or_404(Familiar, pk=pk)
    if request.method == 'POST':
        form = FamiliarForm(request.POST, instance=familiar)
        if form.is_valid():
            form.save()
            return redirect('familiares')
    else:
        form = FamiliarForm(instance=familiar)
    return render(request, 'gestion/familiar_form.html', {'form': form, 'accion': 'Editar'})

@login_required
def familiar_eliminar(request, pk):
    familiar = get_object_or_404(Familiar, pk=pk)
    if request.method == 'POST':
        familiar.delete()
        return redirect('familiares')
    return render(request, 'gestion/familiar_confirmar_eliminar.html', {'familiar': familiar})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Medico, Tratamiento
from .forms import MedicoForm, TratamientoForm
from django.shortcuts import render

def home(request):
    return render(request, 'gestion/home.html')


@login_required
def crud_medicos(request):
    medicos = Medico.objects.all()
    return render(request, 'gestion/crud_medicos.html', {'medicos': medicos})

@login_required
def medico_crear(request):
    if request.method == 'POST':
        form = MedicoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('medicos')
    else:
        form = MedicoForm()
    return render(request, 'gestion/medico_form.html', {'form': form, 'accion': 'Crear'})

@login_required
def medico_editar(request, pk):
    medico = get_object_or_404(Medico, pk=pk)
    if request.method == 'POST':
        form = MedicoForm(request.POST, instance=medico)
        if form.is_valid():
            form.save()
            return redirect('medicos')
    else:
        form = MedicoForm(instance=medico)
    return render(request, 'gestion/medico_form.html', {'form': form, 'accion': 'Editar'})

@login_required
def medico_eliminar(request, pk):
    medico = get_object_or_404(Medico, pk=pk)
    if request.method == 'POST':
        medico.delete()
        return redirect('medicos')
    return render(request, 'gestion/medico_confirmar_eliminar.html', {'medico': medico})

@login_required
def crud_historial(request):
    historiales = Tratamiento.objects.all()
    return render(request, 'gestion/crud_historial.html', {'historiales': historiales})

@login_required
def historial_crear(request):
    if request.method == 'POST':
        form = TratamientoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('historial')
    else:
        form = TratamientoForm()
    return render(request, 'gestion/historial_form.html', {'form': form, 'accion': 'Crear'})

@login_required
def historial_editar(request, pk):
    historial = get_object_or_404(Tratamiento, pk=pk)
    if request.method == 'POST':
        form = TratamientoForm(request.POST, instance=historial)
        if form.is_valid():
            form.save()
            return redirect('historial')
    else:
        form = TratamientoForm(instance=historial)
    return render(request, 'gestion/historial_form.html', {'form': form, 'accion': 'Editar'})

@login_required
def historial_eliminar(request, pk):
    historial = get_object_or_404(Tratamiento, pk=pk)
    if request.method == 'POST':
        historial.delete()
        return redirect('historial')
    return render(request, 'gestion/historial_confirmar_eliminar.html', {'historial': historial})

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegistroUsuarioForm
from django.contrib import messages

def registro(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Usuario registrado correctamente.")
            return redirect('login')
    else:
        form = RegistroUsuarioForm()
    return render(request, 'gestion/registro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'gestion/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    return render(request, 'gestion/dashboard.html')


