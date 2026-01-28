from django.db import models
from django.core.validators import MinValueValidator

class Airport(models.Model):
    # Model representing an airport
    code = models.CharField(max_length=3, unique=True, help_text="3-letter airport code")
    name = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f"{self.code} - {self.name}"

class Route(models.Model):
    # Model representing a route between airports
    POSITION_CHOICES = [
        ('left', 'Left'),
        ('right', 'Right'),
        ('straight', 'Straight'),
    ]
    
    source = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name='outgoing_routes')
    destination = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name='incoming_routes')
    position = models.CharField(max_length=10, choices=POSITION_CHOICES)
    duration = models.IntegerField(validators=[MinValueValidator(1)], help_text="Duration in minutes")
    
    def __str__(self):
        return f"{self.source.code} → {self.destination.code} ({self.position}) - {self.duration}min"
    
    class Meta:
        ordering = ['source__code', 'position', 'duration']