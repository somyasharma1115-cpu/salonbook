from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import BookingForm

def book(request):
    form = BookingForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/?success=1')
    return render(request, 'bookings/book.html', {'form': form})