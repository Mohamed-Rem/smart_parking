from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Parking, Reservation, Place, Historique

# Vérifie si l’utilisateur est superuser
def is_admin(user):
    return user.is_superuser

def is_admin(user):
    return user.is_superuser

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    users = User.objects.all().order_by('date_joined')
    reservations = Reservation.objects.all().order_by('-created_at')
    historiques = Historique.objects.all().order_by('-timestamp')
    parkings = Parking.objects.all()  

    total_parkings = Parking.objects.count()
    total_places = Place.objects.count()
    total_reservations = Reservation.objects.count()

    context = {
        'users': users,
        'parkings': parkings,          
        'reservations': reservations,
        'historiques': historiques,
        'total_parkings': total_parkings,
        'total_places': total_places,
        'total_reservations': total_reservations,
    }

    return render(request, 'parking/admin_dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def admin_cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id)

    # Libérer la place
    place = reservation.place
    place.is_reserved = False
    place.save()

    reservation.delete()
    messages.success(request, "Réservation annulée par admin.")
    return redirect("admin_dashboard")


@login_required
@user_passes_test(is_admin)
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user.is_superuser:
        messages.error(request, "Vous ne pouvez pas supprimer un administrateur.")
        return redirect('admin_dashboard')

    user.delete()
    messages.success(request, "Utilisateur supprimé avec succès.")
    return redirect('admin_dashboard')


@login_required
@user_passes_test(is_admin)
def toggle_user_active(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if user.is_superuser:
        messages.error(request, "Impossible de modifier un administrateur.")
        return redirect('admin_dashboard')

    user.is_active = not user.is_active
    user.save()
    status = "banni" if not user.is_active else "réactivé"
    messages.success(request, f"Utilisateur {status} avec succès.")
    return redirect('admin_dashboard')
