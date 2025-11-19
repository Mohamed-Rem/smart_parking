from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Parking, Place, Historique
from datetime import datetime, timedelta
import random

@login_required
def parking_detail(request, parking_id):
    parking = get_object_or_404(Parking, id=parking_id)
    places = parking.places.all().order_by("number")

    # Simuler des données pour le graphique (ex : taux d’occupation par heure)
    labels = []
    data = []
    now = datetime.now()
    for i in range(8):  # les 8 dernières heures
        labels.append((now - timedelta(hours=7 - i)).strftime("%H:%M"))
        data.append(random.randint(40, 100))  # à remplacer par des vraies données plus tard

    context = {
        'parking': parking,
        'places': places,
        'labels': labels,
        'data': data,
    }
    return render(request, 'parking/parking_detail.html', context)
