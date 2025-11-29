
from django.contrib import admin
from .models import Cliente, Producto, Servicio, ServicioBase, ConsumoProducto, Colaborador, Proveedor

admin.site.register(Cliente)
admin.site.register(Producto)
admin.site.register(Servicio)
admin.site.register(ServicioBase)
admin.site.register(ConsumoProducto)
admin.site.register(Proveedor)
admin.site.register(Colaborador)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio_venta', 'stock_actual', 'stock_minimo', 'bajo_minimo')
    search_fields = ('nombre',)
    list_filter = ('stock_actual',)

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'fecha_nacimiento', 'activo')
    search_fields = ('nombre', 'telefono')

# Register your models here.
