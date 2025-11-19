import random
from datetime import datetime, timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

from .models import Parking, Place, Reservation


def generate_code():
    return ''.join(random.choices('0123456789', k=5))


@login_required
def reserve_place(request, parking_id):
    parking = get_object_or_404(Parking, id=parking_id)
    places = parking.places.filter(is_reserved=False, is_occupied=False)

    if request.method == "POST":
        place_id = request.POST.get("place_id")
        selected_place = get_object_or_404(Place, id=place_id)

        entry_code = generate_code()
        exit_code = generate_code()

        reservation = Reservation.objects.create(
            user=request.user,
            place=selected_place,
            start_time=datetime.now(),
            end_time=datetime.now() + timedelta(hours=2),
            entry_code=entry_code,
            exit_code=exit_code,
            is_confirmed=True
        )

        selected_place.is_reserved = True
        selected_place.save()

        # Email
        send_mail(
            subject="Confirmation Smart Parking",
            message=f"""
            Bonjour {request.user.username},

            Votre réservation est confirmée.

            ➡️ Code d'entrée : {entry_code}
            ➡️ Code de sortie : {exit_code}

            Place : {selected_place.number}
            Parking : {parking.name}

            Merci d'utiliser Smart Parking.
            """,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[request.user.email],
            fail_silently=False,
        )

        messages.success(request, "Réservation réussie.")
        return redirect("parking_detail", parking_id=parking.id)

    return render(request, "parking/reserve_place.html", {"parking": parking, "places": places})
