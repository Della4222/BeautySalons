from django.contrib import admin
from .models import Service, Product, Employee, Appointment, Payment, Commission

# Register your models here.
admin.site.register(Service)
admin.site.register(Product)
admin.site.register(Employee)
admin.site.register(Appointment)
admin.site.register(Payment)
admin.site.register(Commission)