from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Sensor, Motor, SensorMotor, DadosSensor
from .form import SensorForm, MotorForm, SensorMotorForm, DadosSensorForm


# ==============================
# CRUD SENSOR
# ==============================
class SensorListView(ListView):
    model = Sensor
    template_name = "sensor_list.html"
    context_object_name = "sensores"


class SensorCreateView(CreateView):
    model = Sensor
    form_class = SensorForm
    template_name = "sensor_form.html"
    success_url = reverse_lazy("sensor_list")


class SensorUpdateView(UpdateView):
    model = Sensor
    form_class = SensorForm
    template_name = "sensor_form.html"
    success_url = reverse_lazy("sensor_list")


class SensorDeleteView(DeleteView):
    model = Sensor
    template_name = "sensor_confirm_delete.html"
    success_url = reverse_lazy("sensor_list")


# ==============================
# CRUD MOTOR
# ==============================
class MotorListView(ListView):
    model = Motor
    template_name = "motor_list.html"
    context_object_name = "motores"


class MotorCreateView(CreateView):
    model = Motor
    form_class = MotorForm
    template_name = "motor_form.html"
    success_url = reverse_lazy("motor_list")


class MotorUpdateView(UpdateView):
    model = Motor
    form_class = MotorForm
    template_name = "motor_form.html"
    success_url = reverse_lazy("motor_list")


class MotorDeleteView(DeleteView):
    model = Motor
    template_name = "motor_confirm_delete.html"
    success_url = reverse_lazy("motor_list")


# ==============================
# CRUD SENSOR-MOTOR (RELACIONAMENTO)
# ==============================
class SensorMotorListView(ListView):
    model = SensorMotor
    template_name = "sensormotor_list.html"
    context_object_name = "sensores_motores"


class SensorMotorCreateView(CreateView):
    model = SensorMotor
    form_class = SensorMotorForm
    template_name = "sensormotor_form.html"
    success_url = reverse_lazy("sensormotor_list")


class SensorMotorUpdateView(UpdateView):
    model = SensorMotor
    form_class = SensorMotorForm
    template_name = "sensormotor_form.html"
    success_url = reverse_lazy("sensormotor_list")


class SensorMotorDeleteView(DeleteView):
    model = SensorMotor
    template_name = "sensormotor_confirm_delete.html"
    success_url = reverse_lazy("sensormotor_list")


# ==============================
# CRUD DADOS DO SENSOR
# ==============================
class DadosSensorListView(ListView):
    model = DadosSensor
    template_name = "dadossensor_list.html"
    context_object_name = "dados_sensores"


class DadosSensorCreateView(CreateView):
    model = DadosSensor
    form_class = DadosSensorForm
    template_name = "dadossensor_form.html"
    success_url = reverse_lazy("dadossensor_list")


class DadosSensorUpdateView(UpdateView):
    model = DadosSensor
    form_class = DadosSensorForm
    template_name = "dadossensor_form.html"
    success_url = reverse_lazy("dadossensor_list")


class DadosSensorDeleteView(DeleteView):
    model = DadosSensor
    template_name = "dadossensor_confirm_delete.html"
    success_url = reverse_lazy("dadossensor_list")