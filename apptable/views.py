from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *
from django.db.models import Prefetch

MODELS_MAP = {
    'address': (Address, AddressForm),
    'breed': (Breed, BreedForm),
    'client': (Client, ClientForm),
    'doctor': (Doctor, DoctorForm),
    'procedure': (Procedure, ProcedureForm),
    'vaccination': (Vaccination, VaccinationForm),
    'warehouse': (Warehouse, WarehouseForm),
    'pet': (Pet, PetForm),
    'appointment': (Appointment, AppointmentForm),
    'prescription': (Prescription, PrescriptionForm),
}


TABLES_RU = {
    'address': 'Адрес',
    'breed': 'Порода',
    'client': 'Клиент',
    'doctor': 'Врач',
    'procedure': 'Процедура',
    'vaccination': 'Вакцинация',
    'warehouse': 'Склад',
    'pet': 'Питомец',
    'appointment': 'Приём',
    'prescription': 'Назначение',
}

def index(request):
    return render(request, 'index.html', {
        'models': MODELS_MAP.keys(),
        'translations': TABLES_RU
    })


def table_view(request, table_name):
    model, form_class = MODELS_MAP.get(table_name)
    data = model.objects.all()
    return render(request, 'table.html', {
        'data': data,
        'table_name': table_name,
        'table_name_ru': TABLES_RU.get(table_name, table_name),
        'model': model
    })

def add_record(request, table_name):
    model, form_class = MODELS_MAP.get(table_name)
    if request.method == 'POST':
        form = form_class(request.POST)
        if form.is_valid():
            form.save()
            return redirect('table_view', table_name=table_name)
    else:
        form = form_class()
    return render(request, 'form.html', {
        'form': form,
        'table_name': table_name,
        'table_name_ru': TABLES_RU.get(table_name, table_name)
    })

def edit_record(request, table_name, pk):
    model, form_class = MODELS_MAP.get(table_name)
    obj = get_object_or_404(model, pk=pk)
    if request.method == 'POST':
        form = form_class(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('table_view', table_name=table_name)
    else:
        form = form_class(instance=obj)
    return render(request, 'form.html', {
        'form': form,
        'table_name': table_name,
        'table_name_ru': TABLES_RU.get(table_name, table_name),
        'is_edit': True
    })

def delete_record(request, table_name, pk):
    model, _ = MODELS_MAP.get(table_name)
    obj = get_object_or_404(model, pk=pk)
    obj.delete()
    return redirect('table_view', table_name=table_name)

def animal_list(request):

    animals = Pet.objects.select_related('client', 'breed').all()
    return render(request, 'animal_list.html', {'animals': animals})


def animal_detail(request, pk):

    animal = get_object_or_404(
        Pet.objects.select_related('client', 'breed').prefetch_related(
            Prefetch('appointment_set', queryset=Appointment.objects.prefetch_related('prescription_set__procedure'))
        ),
        pk=pk
    )
    return render(request, 'animal_detail.html', {'animal': animal})

def appointment_list(request):

    appointments = Appointment.objects.select_related('pet__client', 'doctor').all()

    date_param = request.GET.get('date', '')
    if date_param:
        appointments = appointments.filter(date=date_param)

    return render(request, 'appointment_list.html', {
        'appointments': appointments,
        'selected_date': date_param,
    })

def owner_create(request):

    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('animal_list')
    else:
        form = ClientForm()

    return render(request, 'form.html', {
        'form': form,
        'table_name': 'client',
        'table_name_ru': 'Владелец (Клиент)'
    })