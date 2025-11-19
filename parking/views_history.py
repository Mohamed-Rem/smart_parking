from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Historique, Parking
import csv
from django.http import HttpResponse

@login_required
def parking_history(request, parking_id):
    parking = Parking.objects.get(id=parking_id)
    history = Historique.objects.filter(parking=parking).order_by('-timestamp')

    context = {
        "parking": parking,
        "history": history
    }
    return render(request, "parking/parking_history.html", context)

@login_required
def export_history_csv(request, parking_id):
    parking = Parking.objects.get(id=parking_id)
    history = Historique.objects.filter(parking=parking).order_by('-timestamp')

    # Configuration de la réponse HTTP (fichier téléchargeable)
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="historique_{parking.name}.csv"'

    writer = csv.writer(response)
    
    # En-têtes CSV
    writer.writerow(['Action', 'Place', 'Utilisateur', 'Date'])

    # Lignes des données
    for h in history:
        writer.writerow([
            "Entrée" if h.action == "entry" else "Sortie",
            h.place.number if h.place else "-",
            h.user.username,
            h.timestamp.strftime("%d/%m/%Y %H:%M")
        ])

    return response
