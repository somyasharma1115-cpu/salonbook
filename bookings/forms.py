from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'phone', 'service', 'date_time']
        widgets = {'date_time': forms.DateTimeInput(attrs={'type': 'datetime-local'})}