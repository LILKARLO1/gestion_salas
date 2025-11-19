from django.db import models
from django.utils import timezone
from datetime import timedelta


class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad_maxima = models.IntegerField()
    disponible = models.BooleanField(default=True)

    def str(self):
        return self.nombre

    def actualizar_disponibilidad(self):
        """
        Marca la sala como disponible u ocupada según si tiene
        reservas con hora_fin en el futuro.
        """
        reserva_activa = self.reserva_set.filter(
            hora_fingt=timezone.now()
        ).exists()

        self.disponible = not reserva_activa
        # solo actualizamos el campo disponible
        self.save(update_fields=["disponible"])


class Reserva(models.Model):
    rut = models.CharField(max_length=12)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    hora_inicio = models.DateTimeField(default=timezone.now)
    hora_fin = models.DateTimeField(blank=True, null=True)

    def save(self, args, **kwargs):
        """
        Si la reserva es nueva y no trae hora_fin,
        se asume duración de 2 horas desde hora_inicio.
        """
        if not self.pk and not self.hora_fin:
            inicio = self.hora_inicio or timezone.now()
            self.hora_fin = inicio + timedelta(hours=2)

        super().save(args, **kwargs)

        # después de guardar, actualizamos la sala
        self.sala.actualizar_disponibilidad()

    def str__(self):
        return f"Reserva {self.rut} - {self.sala.nombre}"