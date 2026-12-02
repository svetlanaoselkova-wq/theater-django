from django import forms
from django.utils import timezone
from .models import Booking
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ('row', 'seat')
    def __init__(self, *args, performance, **kwargs):
        super().__init__(*args, **kwargs)
        self.performance = performance
        self.fields['row'] = forms.TypedChoiceField(label='Ряд', coerce=int, choices=[(i, i) for i in range(1, performance.rows+1)])
        self.fields['seat'] = forms.TypedChoiceField(label='Место', coerce=int, choices=[(i, i) for i in range(1, performance.seats_per_row+1)])
    def clean(self):
        data = super().clean()
        if self.performance.starts_at <= timezone.now():
            raise forms.ValidationError('Этот показ уже начался. Выберите другую дату.')
        if Booking.objects.filter(performance=self.performance, row=data.get('row'), seat=data.get('seat')).exists():
            raise forms.ValidationError('Это место уже занято. Выберите другое.')
        return data
