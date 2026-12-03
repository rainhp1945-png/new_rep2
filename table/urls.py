from django.contrib import admin
from django.urls import path
from apptable import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.index, name='index'),
    path('table/<str:table_name>/', views.table_view, name='table_view'),
    path('table/<str:table_name>/add/', views.add_record, name='add_record'),
    path('table/<str:table_name>/edit/<int:pk>/', views.edit_record, name='edit_record'),
    path('table/<str:table_name>/delete/<int:pk>/', views.delete_record, name='delete_record'),

    path('animals/', views.animal_list, name='animal_list'),
    path('animals/<int:pk>/', views.animal_detail, name='animal_detail'),
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('owners/create/', views.owner_create, name='owner_create'),
]