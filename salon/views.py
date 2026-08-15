from django.shortcuts import render, redirect, get_object_or_404
from .models import Appointment, Service, Product, Employee
from .forms import AppointmentForm, ServiceForm, ProductForm, EmployeeForm
from django.utils import timezone

# --- Dashboard View ---

def dashboard(request):
    # Get counts
    appointment_count = Appointment.objects.count()
    service_count = Service.objects.count()
    product_count = Product.objects.count()
    employee_count = Employee.objects.count()

    # Get upcoming appointments (e.g., next 5)
    upcoming_appointments = Appointment.objects.filter(appointment_time__gte=timezone.now()).order_by('appointment_time')[:5]

    context = {
        'appointment_count': appointment_count,
        'service_count': service_count,
        'product_count': product_count,
        'employee_count': employee_count,
        'upcoming_appointments': upcoming_appointments,
    }
    return render(request, 'salon/dashboard.html', context)


# --- Appointment Views ---
# (Your existing appointment views are here)
def appointment_list(request):
    appointments = Appointment.objects.all().order_by('appointment_time')
    return render(request, 'salon/appointment_list.html', {'appointments': appointments})

def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    
    return render(request, 'salon/appointment_form.html', {'form': form, 'title': 'Create a New Appointment'})

def appointment_update(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm(instance=appointment)
    
    return render(request, 'salon/appointment_form.html', {'form': form, 'title': 'Update Appointment'})

def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        return redirect('appointment_list')
    
    context = {
        'object': appointment,
        'type': 'Appointment',
        'cancel_url': 'appointment_list'
    }
    return render(request, 'salon/confirm_delete.html', context)

# --- Service Views ---
# (Your existing service views are here)
def service_list(request):
    services = Service.objects.all()
    return render(request, 'salon/service_list.html', {'services': services})

def service_create(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('service_list')
    else:
        form = ServiceForm()
    return render(request, 'salon/service_form.html', {'form': form, 'title': 'Create a New Service'})

def service_update(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            return redirect('service_list')
    else:
        form = ServiceForm(instance=service)
    return render(request, 'salon/service_form.html', {'form': form, 'title': 'Update Service'})

def service_delete(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        service.delete()
        return redirect('service_list')
    
    context = {
        'object': service,
        'type': 'Service',
        'cancel_url': 'service_list'
    }
    return render(request, 'salon/confirm_delete.html', context)

# --- Product Views ---
# (Your existing product views are here)
def product_list(request):
    products = Product.objects.all()
    return render(request, 'salon/product_list.html', {'products': products})

def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'salon/product_form.html', {'form': form, 'title': 'Create a New Product'})

def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'salon/product_form.html', {'form': form, 'title': 'Update Product'})

def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    
    context = {
        'object': product,
        'type': 'Product',
        'cancel_url': 'product_list'
    }
    return render(request, 'salon/confirm_delete.html', context)

# --- Employee Views ---
# (Your existing employee views are here)
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'salon/employee_list.html', {'employees': employees})

def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'salon/employee_form.html', {'form': form, 'title': 'Add New Employee'})

def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'salon/employee_form.html', {'form': form, 'title': 'Update Employee'})

def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    
    context = {
        'object': employee,
        'type': 'Employee',
        'cancel_url': 'employee_list'
    }
    return render(request, 'salon/confirm_delete.html', context)