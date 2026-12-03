from django import forms
from .models import Address, Breed, Client, Doctor, Procedure, Vaccination, Warehouse, Pet, Appointment, Prescription

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = '__all__'

class BreedForm(forms.ModelForm):
    class Meta:
        model = Breed
        fields = '__all__'

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = '__all__'

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = '__all__'

class ProcedureForm(forms.ModelForm):
    class Meta:
        model = Procedure
        fields = '__all__'

class VaccinationForm(forms.ModelForm):
    class Meta:
        model = Vaccination
        fields = '__all__'

class WarehouseForm(forms.ModelForm):
    class Meta:
        model = Warehouse
        fields = '__all__'

class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = '__all__'

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = '__all__'

class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = '__all__'