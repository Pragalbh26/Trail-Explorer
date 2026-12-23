import json
from django.core.management.base import BaseCommand
from django.contrib.gis.geos import GEOSGeometry
from core.models import TrailGraph

class Command(BaseCommand):
    help = 'Loads famous trails from a GeoJSON file into PostGIS'

    def handle(self, *args, **kwargs):
        file_path = 'famous_trails.geojson'
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                geojson_data = json.load(f)
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f"Could not find {file_path}. Make sure it is in the same folder as manage.py"))
            return

        features = geojson_data.get('features', [])
        self.stdout.write(f"Found {len(features)} total features in the GeoJSON file.")
        
        success_count = 0
        
        for feature in features:
            try:
                geom = GEOSGeometry(json.dumps(feature['geometry']))
                
                if geom.geom_type == 'MultiLineString':
                    geom = geom[0]
                    
                if geom.geom_type == 'LineString':
                    name = feature['properties'].get('name', 'Unnamed Famous Trail')
                    
                    # Updated to match your exact models.py schema
                    TrailGraph.objects.create(
                        name=name,
                        path=geom, 
                        cv_hazard_weight=1.0
                    )
                    success_count += 1
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Failed to save feature: {e}"))
                continue
                
        self.stdout.write(self.style.SUCCESS(f'Successfully loaded {success_count} real trails into PostGIS!'))