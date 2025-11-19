from django import forms
from .models import Reserva, Sala


class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut', 'sala']
        labels = {
            'rut': 'RUT de quien reserva',
            'sala': 'Sala a reservar',
        }

    def init(self, args, **kwargs):
        super().init(args, **kwargs)
        # Solo mostrar salas disponibles en el formulario
        self.fields['sala'].queryset = Sala.objects.filter(disponible=True)