from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# We must explicitly import every view we want to use in our URLs
from .views import (
    TrailViewSet, 
    HikeLogViewSet, 
    HazardReportViewSet, 
    HazardReportView, 
    get_route_strategy
)

# The router automatically builds URLs for our standard database models
router = DefaultRouter()
router.register(r'trails', TrailViewSet, basename='trail')
router.register(r'hikes', HikeLogViewSet, basename='hike')
router.register(r'hazards', HazardReportViewSet, basename='hazard')

urlpatterns = [
    # Standard Model URLs
    path('', include(router.urls)),
    
    # JWT Authentication Endpoints (For React Login)
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Custom Endpoints
    path('trails/<str:trail_name>/hazard/', HazardReportView.as_view(), name='report-hazard'),
    path('route-strategy/<int:trail_id>/', get_route_strategy, name='route_strategy'),
]