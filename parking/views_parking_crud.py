from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Parking, Place


def is_admin(user):
    return user.is_superuser

# ---------------------------
# AJOUTER un parking
# ---------------------------
@login_required
@user_passes_test(is_admin)
def add_parking(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        city = request.POST.get("city")
        location = request.POST.get("location")
        mac = request.POST.get("mac")
        total = int(request.POST.get("total_places"))

        # 1) Créer le parking
        parking = Parking.objects.create(
            name=name,
            city=city,
            location=location,
            esp_mac_address=mac,
            total_places=total,
            available_places=total
        )

        # 2) Créer automatiquement les places 1..N
        for number in range(1, total + 1):
            Place.objects.create(
                parking=parking,
                number=number,
                is_occupied=False,
                is_reserved=False
            )

        messages.success(request, "Parking ajouté avec succès avec toutes ses places.")
        return redirect("dashboard")

    return render(request, "parking/add_parking.html")

# ---------------------------
# MODIFIER un parking
# ---------------------------
@login_required
@user_passes_test(is_admin)
def edit_parking(request, parking_id):
    parking = get_object_or_404(Parking, id=parking_id)

    if request.method == 'POST':
        parking.name = request.POST.get("name")
        parking.city = request.POST.get("city")
        parking.location = request.POST.get("location")
        parking.esp_mac_address = request.POST.get("mac")

        old_total = parking.total_places
        new_total = int(request.POST.get("total_places"))

        parking.total_places = new_total
        parking.save()

        # Liste des numéros existants
        existing_numbers = list(parking.places.values_list('number', flat=True))

        # ------------------------------------
        # AJOUTER DES PLACES MANQUANTES
        # ------------------------------------
        if new_total > old_total:
            for number in range(old_total + 1, new_total + 1):
                if number not in existing_numbers:
                    Place.objects.create(
                        parking=parking,
                        number=number,
                        is_occupied=False,
                        is_reserved=False
                    )

        # ------------------------------------
        # SUPPRIMER LES PLACES EN TROP
        # ------------------------------------
        elif new_total < old_total:
            Place.objects.filter(parking=parking, number__gt=new_total).delete()

        # ------------------------------------
        # RECALCUL des places libres
        # ------------------------------------
        occupied = parking.places.filter(is_occupied=True).count()
        reserved = parking.places.filter(is_reserved=True).count()
        parking.available_places = new_total - occupied - reserved
        parking.save()

        messages.success(request, "Parking modifié avec succès.")
        return redirect("dashboard")

    return render(request, "parking/edit_parking.html", {"parking": parking})



# ---------------------------
# SUPPRIMER un parking
# ---------------------------
@login_required
@user_passes_test(is_admin)
def delete_parking(request, parking_id):
    parking = get_object_or_404(Parking, id=parking_id)
    parking.delete()
    messages.success(request, "Parking supprimé.")
    return redirect("dashboard")
