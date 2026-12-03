from django.db import models

# Create your models here.
from django.db import models

class Address(models.Model):
    house = models.IntegerField(verbose_name="Дом")
    street = models.CharField(max_length=255, verbose_name="Улица")
    apartment = models.IntegerField(verbose_name="Квартира")
    def __str__(self): return f"{self.street}, {self.house}"

class Breed(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")
    def __str__(self): return self.name

class Client(models.Model):
    fio = models.CharField(max_length=255, verbose_name="ФИО")
    phone = models.IntegerField(verbose_name="Номер")
    address = models.ForeignKey(Address, on_delete=models.CASCADE, verbose_name="Адрес")
    def __str__(self): return self.fio

class Doctor(models.Model):
    fio = models.CharField(max_length=255, verbose_name="ФИО")
    specialization = models.CharField(max_length=255, verbose_name="Специализация")
    license_num = models.IntegerField(verbose_name="Лицензионный номер")
    schedule = models.IntegerField(verbose_name="График работы")
    def __str__(self): return self.fio

class Procedure(models.Model):
    vaccination = models.CharField(max_length=255, verbose_name="Прививка", blank=True)
    bandage = models.CharField(max_length=255, verbose_name="Перевязка", blank=True)
    operation = models.CharField(max_length=255, verbose_name="Операция", blank=True)
    def __str__(self): return f"Процедура {self.id}"

class Vaccination(models.Model):
    vaccine = models.CharField(max_length=255, verbose_name="Вакцина")
    date = models.DateField(verbose_name="Дата")
    next_date = models.DateField(verbose_name="След. дата вакцинации")
    def __str__(self): return self.vaccine

class Warehouse(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")
    type = models.CharField(max_length=255, verbose_name="Тип")
    expiry_date = models.DateField(verbose_name="Срок годности")
    stock = models.IntegerField(verbose_name="Остаток на складе")
    def __str__(self): return self.name

class Pet(models.Model):
    name = models.CharField(max_length=255, verbose_name="Имя")
    nickname = models.CharField(max_length=255, verbose_name="Кличка")
    breed = models.ForeignKey(Breed, on_delete=models.CASCADE, verbose_name="Порода")
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Клиент")
    birth_date = models.DateField(verbose_name="Дата рождения")
    gender = models.CharField(max_length=10, verbose_name="Пол")
    health = models.CharField(max_length=255, verbose_name="Здоровье")
    def __str__(self): return self.nickname

class Appointment(models.Model):
    date = models.DateField(verbose_name="Дата")
    time = models.TimeField(verbose_name="Время")
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, verbose_name="Питомец")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="Врач")
    prescription_text = models.CharField(max_length=255, verbose_name="Назначение")
    cost = models.CharField(max_length=50, verbose_name="Стоимость")
    def __str__(self): return f"Приём {self.date}"

class Prescription(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, verbose_name="Назначение (Приём)")
    procedure = models.ForeignKey(Procedure, on_delete=models.CASCADE, verbose_name="Процедура")
    def __str__(self): return f"Назначение {self.id}"