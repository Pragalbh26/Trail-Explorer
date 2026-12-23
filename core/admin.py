from django.contrib.gis import admin
from .models import TrailGraph, UserProfile, HikeLog

@admin.register(TrailGraph)
class TrailGraphAdmin(admin.GISModelAdmin):
    list_display = ('name', 'base_difficulty', 'cv_hazard_weight', 'last_hazard_update')
    # GISModelAdmin automatically provides an OpenStreetMap widget for LineStringFields

admin.site.register(UserProfile)
admin.site.register(HikeLog)