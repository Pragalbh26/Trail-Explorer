from celery import shared_task
from .models import HazardReport, TrailGraph
from .ml_service import analyze_hazard_image

@shared_task
def process_hazard_image_task(report_id):
    report = HazardReport.objects.get(id=report_id)
    
    # Run the heavy PyTorch inference
    detected_class, confidence, weight = analyze_hazard_image(report.image.path)
    
    # Update the report
    report.detected_class = detected_class
    report.confidence_score = confidence
    report.save()
    
    # Update the Trail weight dynamically
    trail = report.trail
    trail.cv_hazard_weight += weight
    trail.save()
    
    return f"Processed {report_id}: {detected_class}"