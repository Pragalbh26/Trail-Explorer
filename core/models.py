from django.contrib.gis.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    base_fitness_level = models.IntegerField(default=5) # 1-10 scale
    avg_pace_kmh = models.FloatField(default=4.0)

    def __str__(self):
        return f"{self.user.username}'s Profile"

class TrailGraph(models.Model):
    name = models.CharField(max_length=100)
    # PostGIS field to store the actual hiking route on a map
    path = models.LineStringField(srid=4326) 
    base_difficulty = models.IntegerField(default=1)
    elevation_gain_m = models.FloatField(default=0.0)
    
    # Future-proofing for the Computer Vision AI
    cv_hazard_weight = models.FloatField(default=1.0) 
    last_hazard_update = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

class HikeLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    trail = models.ForeignKey(TrailGraph, on_delete=models.CASCADE)
    date_completed = models.DateField(auto_now_add=True)
    time_taken_mins = models.IntegerField()
    weather_condition = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.user.username} hiked {self.trail.name}"

class HazardReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    trail = models.ForeignKey(TrailGraph, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='hazards/')
    location = models.PointField(srid=4326) # Exact GPS point of the photo
    reported_at = models.DateTimeField(auto_now_add=True)
    
    # The ML model will fill these in after processing
    detected_class = models.CharField(max_length=50, blank=True, null=True) 
    confidence_score = models.FloatField(default=0.0)

    def __str__(self):
        return f"Hazard on {self.trail.name} by {self.user.username}"