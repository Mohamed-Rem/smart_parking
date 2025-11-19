from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

from .models import Parking, Reservation, Place, Historique


# ====================================
# 1) VERIFY CODE (ENTRY / EXIT)
# ====================================
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Parking, Reservation, Historique

@csrf_exempt
def verify_code(request):
    code = request.GET.get("code")
    mac = request.GET.get("mac")

    if not code or not mac:
        return HttpResponse("ERROR")

    try:
        parking = Parking.objects.get(esp_mac_address=mac)
    except Parking.DoesNotExist:
        return HttpResponse("INVALID")

    # ------ Code d'entrée ------
    try:
        reservation = Reservation.objects.get(entry_code=code)

        Historique.objects.create(
            user=reservation.user,
            parking=parking,
            place=reservation.place,
            action="entry"
        )

        place_number = reservation.place.number
        return HttpResponse(f"ENTRY:{place_number}")
    except Reservation.DoesNotExist:
        pass

    # ------ Code de sortie ------
    try:
        reservation = Reservation.objects.get(exit_code=code)

        Historique.objects.create(
            user=reservation.user,
            parking=parking,
            place=reservation.place,
            action="exit"
        )

        place_number = reservation.place.number
        return HttpResponse(f"EXIT:{place_number}")
    except Reservation.DoesNotExist:
        pass

    return HttpResponse("INVALID")


# ====================================
# 2) UPDATE PLACES
# ====================================
@csrf_exempt
def update_places(request):
    if request.method != "POST":
        return JsonResponse({"status": "ERROR"})

    try:
        body = json.loads(request.body)
    except:
        return JsonResponse({"status": "ERROR", "message": "invalid JSON"})

    mac = body.get("mac")
    places_list = body.get("places")

    try:
        parking = Parking.objects.get(esp_mac_address=mac)
    except Parking.DoesNotExist:
        return JsonResponse({"status": "ERROR", "message": "Parking not found"})

    parking_places = parking.places.all().order_by("number")

    if len(places_list) != parking_places.count():
        return JsonResponse({"status": "ERROR", "message": "Count mismatch"})

    available = 0

    for i, place in enumerate(parking_places):
        occupied = bool(places_list[i])
        place.is_occupied = occupied

        if not occupied and not place.is_reserved:
            available += 1

        place.save()

    parking.available_places = available
    parking.save()

    return JsonResponse({"status": "UPDATED"})

# ====================================
# 3) GET PARKING STATUS (AJAX auto-refresh)
# ====================================
def get_parking_status(request, parking_id):
    try:
        parking = Parking.objects.get(id=parking_id)
    except Parking.DoesNotExist:
        return JsonResponse({"error": "Parking not found"}, status=404)

    places = parking.places.all().order_by("number")

    data = {
        "available": parking.available_places,
        "total": parking.total_places,
        "places": [
            {
                "number": p.number,
                "occupied": p.is_occupied,
                "reserved": p.is_reserved
            }
            for p in places
        ]
    }
    return JsonResponse(data)