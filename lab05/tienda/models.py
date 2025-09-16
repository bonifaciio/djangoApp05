from django.db import models
from django.core.validators import RegexValidator
from django.db import models


dni_validator = RegexValidator(r"^\d{8}$", "El DNI debe tener 8 dígitos")
tel_validator = RegexValidator(regex=r"^\+?\d{6,15}$", message="Teléfono no válido")


class Categoria(models.Model):
    nombre = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date published')

    def __str__(self):
        return self.nombre
    
class Producto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    stock = models.IntegerField(default=0)
    pub_date = models.DateTimeField('date published')

    def __str__(self):
        return self.nombre

class Cliente(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=120)
    dni = models.CharField(max_length=8, unique=True, validators=[dni_validator])
    telefono = models.CharField(max_length=15, blank=True, validators=[tel_validator])
    direccion = models.CharField(max_length=255, blank=True)
    email = models.EmailField(unique=True)
    fecha_nacimiento = models.DateField()
    pub_date = models.DateTimeField("date published", auto_now_add=True)

    class Meta:
        ordering = ["apellidos", "nombres"]
        verbose_name = "cliente"
        verbose_name_plural = "clientes"

    def __str__(self):
        return f"{self.apellidos}, {self.nombres}"

