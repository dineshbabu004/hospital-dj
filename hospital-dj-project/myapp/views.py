from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AppointmentForm


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')


def appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your appointment has been booked successfully!')
            return redirect('appointment')
    else:
        form = AppointmentForm()
    return render(request, 'appointment.html', {'form': form})
