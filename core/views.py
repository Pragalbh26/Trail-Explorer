import time
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets
from django.shortcuts import get_object_or_404
from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D

from .models import UserProfile, TrailGraph, HikeLog, HazardReport
from .serializers import TrailGraphSerializer, HikeLogSerializer, HazardReportSerializer
from .rl_service import generate_route_strategy
from .ml_service import analyze_hazard_image
from .tasks import process_hazard_image_task

class TrailViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = TrailGraphSerializer

    def get_queryset(self):
        # Look for GPS coordinates in the URL request
        lat = self.request.query_params.get('lat')
        lng = self.request.query_params.get('lng')
        
        if lat and lng:
            # Create a PostGIS spatial point
            user_location = Point(float(lng), float(lat), srid=4326)
            
            # Use PostGIS math to only return trails within 50 kilometers
            return TrailGraph.objects.filter(path__distance_lte=(user_location, D(km=50)))
            
        # Fallback: if no location is provided, return everything
        return TrailGraph.objects.all()

class HikeLogViewSet(viewsets.ModelViewSet):
    queryset = HikeLog.objects.all()
    serializer_class = HikeLogSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
    def get_queryset(self):
        return HikeLog.objects.filter(user=self.request.user)

class HazardReportViewSet(viewsets.ModelViewSet):
    queryset = HazardReport.objects.all()
    serializer_class = HazardReportSerializer

    def perform_create(self, serializer):
        report = serializer.save(user=self.request.user)
        process_hazard_image_task.delay(report.id)

class HazardReportView(APIView):
    authentication_classes = [] 
    permission_classes = []

    def post(self, request, trail_name, format=None):
        # Safely grab the first match, ignoring the duplicate in the database
        trail = TrailGraph.objects.filter(name=trail_name).first()
        
        if not trail:
            return Response({'error': 'Trail not found'}, status=404)
        
        # Directly simulate the AI finding a hazard
        trail.cv_hazard_weight = 4.5 
        trail.save()

        return Response({
            'message': 'Simulated AI Hazard Applied!',
            'trail_name': trail.name,
            'new_weight': trail.cv_hazard_weight
        })

@api_view(['GET'])
def get_route_strategy(request, trail_id):
    try:
        trail = TrailGraph.objects.get(id=trail_id)
        user_profile, created = UserProfile.objects.get_or_create(user=request.user)
        
        success, strategy = generate_route_strategy(user_profile, trail)
        
        return Response({
            "trail_name": trail.name,
            "current_hazard_weight": trail.cv_hazard_weight,
            "survival_predicted": success,
            "recommended_pacing_strategy": strategy
        })
    except TrailGraph.DoesNotExist:
        return Response({"error": "Trail not found"}, status=404)