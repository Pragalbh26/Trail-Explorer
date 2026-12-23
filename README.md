# Trail Explorer (Trail Engine)

A full-stack 3D hiking and spatial routing platform combining interactive **Mapbox GL** terrain visualization, **PPO Reinforcement Learning** route optimization, and **Computer Vision** trail hazard detection.

## Features

- **3D Interactive Terrain Map:** Built with `react-map-gl` and Mapbox GL for 3D elevation, trail overlays (`famous_trails.geojson`), popups, and geolocation controls.
- **RL Route Optimization:** Proximal Policy Optimization (PPO) agent (`train_agent.py`) for intelligent spatial pathfinding and route scoring.
- **CV Hazard Detection:** Computer vision pipeline (`train_vision.py`) trained to detect trail hazards from terrain imagery.
- **Luxury Cinematic UI:** Dark-mode frontend powered by React, Vite, Tailwind CSS, and `motion/react`.
- **Full-Stack Backend:** Django REST backend with JWT authentication and spatial trail management.

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React, Vite, Tailwind CSS, Motion (`motion/react`), `react-map-gl`, Mapbox GL |
| **Backend** | Python, Django, Django REST Framework, JWT Authentication |
| **AI / ML** | PyTorch, Reinforcement Learning (PPO), Computer Vision |
| **Data** | GeoJSON (`famous_trails.geojson`) |

## Project Structure

```text
Trail Explorer/
├── core/                   # Core Django app (models, views, API endpoints)
├── trail_engine/           # Django project settings & routing
├── trail-frontend/         # React + Vite + Tailwind CSS frontend
├── famous_trails.geojson   # Spatial trail dataset
├── train_agent.py          # PPO Reinforcement Learning training script
├── train_vision.py         # Computer Vision hazard detection training script
└── manage.py               # Django CLI utility
