from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from .models import Reservation

@login_required
def user_profile(request):
    user = request.user
    reservations = Reservation.objects.filter(user=user).order_by('-created_at')

    # Modifier les infos de base
    if request.method == "POST" and "update_info" in request.POST:
        new_username = request.POST.get("username")
        new_email = request.POST.get("email")

        if User.objects.exclude(id=user.id).filter(username=new_username).exists():
            messages.error(request, "Ce nom d'utilisateur est déjà pris.")
        else:
            user.username = new_username
            user.email = new_email
            user.save()
            messages.success(request, "Informations mises à jour avec succès.")
        return redirect("user_profile")

    # Modifier le mot de passe
    if request.method == "POST" and "update_password" in request.POST:
        form = PasswordChangeForm(user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Mot de passe changé avec succès.")
            return redirect("user_profile")
        else:
            messages.error(request, "Erreur lors du changement du mot de passe.")
    else:
        form = PasswordChangeForm(user)

    context = {
        "user": user,
        "reservations": reservations,
        "form": form,
    }
    return render(request, "parking/user_profile.html", context)


@login_required
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id, user=request.user)

    # Libérer la place
    place = reservation.place
    place.is_reserved = False
    place.save()

    reservation.delete()
    messages.success(request, "Réservation annulée avec succès.")
    return redirect("user_profile")
