from rest_framework import serializers
from .models import HazardReport, TrailGraph, HikeLog, UserProfile
import json 
from rest_framework import serializers
from core.models import TrailGraph

class TrailGraphSerializer(serializers.ModelSerializer):
    path = serializers.SerializerMethodField()

    class Meta:
        model = TrailGraph
        fields = ['id', 'name', 'path', 'cv_hazard_weight']

    def get_path(self, obj):
        if obj.path:
            # Now json.loads will work perfectly
            return json.loads(obj.path.geojson)
        return None

class HikeLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = HikeLog
        fields = ['id', 'trail', 'date_completed', 'time_taken_mins', 'weather_condition']
        # We don't include the 'user' field here because the API will automatically 
        # assign the logged-in user to the hike.

class HazardReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = HazardReport
        fields = ['id', 'trail', 'image', 'location', 'detected_class', 'confidence_score']
        read_only_fields = ['detected_class', 'confidence_score']