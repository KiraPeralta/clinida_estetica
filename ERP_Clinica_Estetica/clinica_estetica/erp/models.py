from django.db import models
from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    fecha_nacimiento = models.DateField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    stock_actual = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=0)
    imagen_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.nombre
    
class ServicioBase(models.Model):
    nombre = models.CharField(max_length=100)
    precio_base = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre

class Servicio(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    servicios_base = models.ManyToManyField('ServicioBase', blank=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Servicio #{self.id} - {self.cliente.nombre}"
class ConsumoProducto(models.Model):
    servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.cantidad} de {self.producto.nombre} en servicio {self.servicio.id}"
class Colaborador(models.Model):
    nombre = models.CharField(max_length=100)
    cargo = models.CharField(max_length=50)  # Ej: Estilista/Recepcionista
    sueldo = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} ({self.cargo})"
class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

from datetime import date

def aplicar_descuento(self):
        if self.cliente.fecha_nacimiento.month == date.today().month and \
           self.cliente.fecha_nacimiento.day == date.today().day:
           self.total = self.total * 0.80
           return True
        return False
def descontar_stock(self):
    consumos = ConsumoProducto.objects.filter(servicio=self)
    for con in consumos:
        con.producto.stock_actual -= con.cantidad
        con.producto.save()

# Create your models here.
