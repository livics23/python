from django.db import models

# ==============================
# SENSOR
# ==============================
class Sensor(models.Model):
    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)
    unidade_medida = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nome} ({self.tipo})"


# ==============================
# MOTOR
# ==============================
class Motor(models.Model):
    nome = models.CharField(max_length=100)
    potencia = models.DecimalField(max_digits=6, decimal_places=2)
    fabricante = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nome} - {self.fabricante}"


# ==============================
# SENSOR-MOTOR (RELACIONAMENTO)
# ==============================
class SensorMotor(models.Model):
    motor = models.ForeignKey(Motor, on_delete=models.CASCADE)
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE)
    data_instalacao = models.DateField()

    def __str__(self):
        return f"{self.sensor.nome} -> {self.motor.nome}"


# ==============================
# DADOS DO SENSOR
# ==============================
class DadosSensor(models.Model):
    motor_sensor = models.ForeignKey(SensorMotor, on_delete=models.CASCADE)
    valor_lido = models.DecimalField(max_digits=10, decimal_places=2)
    data_hora = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.motor_sensor} | Valor: {self.valor_lido}"