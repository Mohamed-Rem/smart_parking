from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Parking
from django.db.models import Q

@login_required
def dashboard(request):
    query = request.GET.get('q', '')

    # Recherche et filtrage
    if query:
        parkings = Parking.objects.filter(
            Q(name__icontains=query) |
            Q(city__icontains=query)
        )
    else:
        parkings = Parking.objects.all()

    # Calculer le taux d’occupation pour chaque parking
    for p in parkings:
        if p.total_places > 0:
            p.occupation_rate = round(((p.total_places - p.available_places) / p.total_places) * 100, 1)
        else:
            p.occupation_rate = 0

    context = {
        'parkings': parkings,
        'query': query
    }
    return render(request, 'parking/dashboard.html', context)
