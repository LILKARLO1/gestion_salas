from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Sala, Reserva
from .forms import ReservaForm


def home(request):
    salas = Sala.objects.all().order_by("nombre")
    return render(request, "salas/home.html", {"salas": salas})


def detalle_sala(request, sala_id):
    sala = get_object_or_404(Sala, id=sala_id)
    reservas = sala.reserva_set.all().order_by("-hora_inicio")
    return render(request, "salas/detalle_sala.html", {
        "sala": sala,
        "reservas": reservas
    })


def reservar_sala(request):
    if request.method == "POST":
        form = ReservaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = ReservaForm()

    return render(request, "salas/reservar_sala.html", {"form": form})