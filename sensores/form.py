from django import forms
from .models import Sensor, Motor, SensorMotor, DadosSensor

# ==============================
# FORMULÁRIO SENSOR
# ==============================
class SensorForm(forms.ModelForm):
    class Meta:
        model = Sensor
        fields = ['nome', 'tipo', 'unidade_medida']
        labels = {
            'nome': 'Nome do Sensor',
            'tipo': 'Tipo de Sensor',
            'unidade_medida': 'Unidade de Medida',
        }
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo': forms.TextInput(attrs={'class': 'form-control'}),
            'unidade_medida': forms.TextInput(attrs={'class': 'form-control'}),
        }


# ==============================
# FORMULÁRIO MOTOR
# ==============================
class MotorForm(forms.ModelForm):
    class Meta:
        model = Motor
        fields = ['nome', 'potencia', 'fabricante']
        labels = {
            'nome': 'Nome do Motor',
            'potencia': 'Potência (kW)',
            'fabricante': 'Fabricante',
        }
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'potencia': forms.NumberInput(attrs={'class': 'form-control'}),
            'fabricante': forms.TextInput(attrs={'class': 'form-control'}),
        }


# ==============================
# FORMULÁRIO SENSOR-MOTOR
# ==============================
class SensorMotorForm(forms.ModelForm):
    class Meta:
        model = SensorMotor
        fields = ['motor', 'sensor', 'data_instalacao']
        labels = {
            'motor': 'Motor',
            'sensor': 'Sensor',
            'data_instalacao': 'Data de Instalação',
        }
        widgets = {
            'motor': forms.Select(attrs={'class': 'form-control'}),
            'sensor': forms.Select(attrs={'class': 'form-control'}),
            'data_instalacao': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


# ==============================
# FORMULÁRIO DADOS DO SENSOR
# ==============================
class DadosSensorForm(forms.ModelForm):
    class Meta:
        model = DadosSensor
        fields = ['motor_sensor', 'valor_lido']
        labels = {
            'motor_sensor': 'Motor/Sensor',
            'valor_lido': 'Valor Lido',
        }
        widgets = {
            'motor_sensor': forms.Select(attrs={'class': 'form-control'}),
            'valor_lido': forms.NumberInput(attrs={'class': 'form-control'}),
        }