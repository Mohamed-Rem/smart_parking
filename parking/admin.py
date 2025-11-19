from django.contrib import admin
from .models import Parking, Place, Reservation, Historique

admin.site.register(Parking)
admin.site.register(Place)
admin.site.register(Reservation)
admin.site.register(Historique)
