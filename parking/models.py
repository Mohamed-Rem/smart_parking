from django.db import models
from django.contrib.auth.models import User


# =============================
#         PARKING MODEL
# =============================
class Parking(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    esp_mac_address = models.CharField(max_length=50, unique=True)
    total_places = models.IntegerField(default=0)
    available_places = models.IntegerField(default=0)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.city})"


# =============================
#         PLACE MODEL
# =============================
class Place(models.Model):
    parking = models.ForeignKey(Parking, on_delete=models.CASCADE, related_name='places')
    number = models.IntegerField()
    is_occupied = models.BooleanField(default=False)
    is_reserved = models.BooleanField(default=False)

    def __str__(self):
        return f"Place {self.number} - {self.parking.name}"


# =============================
#       RESERVATION MODEL
# =============================
class Reservation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='reservations')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    entry_code = models.CharField(max_length=10, unique=False, null=True, blank=True)
    exit_code = models.CharField(max_length=10, unique=False, null=True, blank=True)

    is_confirmed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reservation {self.entry_code}/{self.exit_code}"


# =============================
#        HISTORIQUE MODEL
# =============================
class Historique(models.Model):
    ACTION_CHOICES = [
        ('entry', 'Entrée'),
        ('exit', 'Sortie'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='historiques')
    parking = models.ForeignKey(Parking, on_delete=models.CASCADE, related_name='historiques')
    place = models.ForeignKey(Place, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=10, choices=ACTION_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_action_display()} - {self.parking.name}"
