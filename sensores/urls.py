from django.urls import path
from .views import (
    SensorListView, SensorCreateView, SensorUpdateView, SensorDeleteView,
    MotorListView, MotorCreateView, MotorUpdateView, MotorDeleteView,
    SensorMotorListView, SensorMotorCreateView, SensorMotorUpdateView, SensorMotorDeleteView,
    DadosSensorListView, DadosSensorCreateView, DadosSensorUpdateView, DadosSensorDeleteView
)

urlpatterns = [
    # ROTAS SENSOR
    path('sensor/', SensorListView.as_view(), name='sensor_list'),
    path('sensor/novo/', SensorCreateView.as_view(), name='sensor_create'),
    path('sensor/editar/<int:pk>/', SensorUpdateView.as_view(), name='sensor_update'),
    path('sensor/excluir/<int:pk>/', SensorDeleteView.as_view(), name='sensor_delete'),

    # ROTAS MOTOR
    path('motor/', MotorListView.as_view(), name='motor_list'),
    path('motor/novo/', MotorCreateView.as_view(), name='motor_create'),
    path('motor/editar/<int:pk>/', MotorUpdateView.as_view(), name='motor_update'),
    path('motor/excluir/<int:pk>/', MotorDeleteView.as_view(), name='motor_delete'),

    # ROTAS SENSORMOTOR
    path('sensormotor/', SensorMotorListView.as_view(), name='sensormotor_list'),
    path('sensormotor/novo/', SensorMotorCreateView.as_view(), name='sensormotor_create'),
    path('sensormotor/editar/<int:pk>/', SensorMotorUpdateView.as_view(), name='sensormotor_update'),
    path('sensormotor/excluir/<int:pk>/', SensorMotorDeleteView.as_view(), name='sensormotor_delete'),

    # ROTAS DADOS SENSOR
    path('dadossensor/', DadosSensorListView.as_view(), name='dadossensor_list'),
    path('dadossensor/novo/', DadosSensorCreateView.as_view(), name='dadossensor_create'),
    path('dadossensor/editar/<int:pk>/', DadosSensorUpdateView.as_view(), name='dadossensor_update'),
    path('dadossensor/excluir/<int:pk>/', DadosSensorDeleteView.as_view(), name='dadossensor_delete'),
]