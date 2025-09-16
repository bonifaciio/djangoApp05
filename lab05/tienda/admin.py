from django.contrib import admin, messages
from django.db.models import F
from .models import Categoria, Producto, Cliente


@admin.action(description="Incrementar stock en 20 unidades")
def incrementar_stock_20(modeladmin, request, queryset):
    actualizadas = queryset.update(stock=F("stock") + 20)
    messages.success(request, f"Stock incrementado en 20 para {actualizadas} producto(s).")



@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "pub_date")
    search_fields = ("nombre",)
    list_filter = ("pub_date",)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "categoria", "precio", "stock", "pub_date")
    list_filter = ("categoria",)
    search_fields = ("nombre",)
    autocomplete_fields = ("categoria",)
    actions = [incrementar_stock_20]  

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("id", "apellidos", "nombres", "dni", "email", "telefono", "fecha_nacimiento", "pub_date")
    search_fields = ("apellidos", "nombres", "dni", "email")
    list_filter = ("fecha_nacimiento",)
    ordering = ("apellidos", "nombres")
    list_per_page = 20
    readonly_fields = ("pub_date",)
    fieldsets = (
        ("Datos personales", {
            "fields": (("nombres", "apellidos"), ("dni", "fecha_nacimiento"))
        }),
        ("Contacto", {
            "fields": (("telefono", "email"), "direccion")
        }),
        ("Auditoría", {
            "fields": ("pub_date",)
        }),
    )
