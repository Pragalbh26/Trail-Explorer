import './index.css';
import { useState, useEffect, useMemo } from 'react';
import { BrowserRouter, Routes, Route, Link, useNavigate } from 'react-router-dom';
import Map, { Source, Layer, Popup, GeolocateControl } from 'react-map-gl/mapbox';
import 'mapbox-gl/dist/mapbox-gl.css';
import { motion } from 'motion/react';

// ==========================================
// PAGE 1: THE ULTRA-PREMIUM LANDING PAGE
// ==========================================
function Landing() {
  return (
    <div className="relative h-screen w-screen bg-black overflow-hidden font-sans">
      <div className="absolute inset-0 z-0">
        <video 
          autoPlay 
          loop 
          muted 
          playsInline
          className="object-cover w-full h-full opacity-60 scale-105"
        >
          <source src="https://cdn.pixabay.com/vimeo/329712071/mountains-22872.mp4?width=1920&hash=85040d2eb29b35bc4ddf2ec77f113e31cdaff8d8" type="video/mp4" />
        </video>
        <div className="absolute inset-0 bg-gradient-to-b from-black/40 via-transparent to-black/80"></div>
      </div>

      <motion.nav 
        initial={{ y: -50, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ duration: 1.2, ease: [0.16, 1, 0.3, 1] }}
        className="absolute top-0 w-full p-8 flex justify-between items-center z-20"
      >
        <div className="text-white text-sm font-light tracking-[0.3em] uppercase">
          Trail Engine
        </div>
        <Link to="/login" className="text-white text-xs font-light tracking-[0.2em] uppercase hover:text-emerald-400 transition-colors">
          Sign In
        </Link>
      </motion.nav>

      <div className="relative z-10 flex flex-col items-center justify-center h-full px-6 text-center">
        <motion.p 
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 1, delay: 0.5, ease: [0.16, 1, 0.3, 1] }}
          className="text-emerald-400 text-xs md:text-sm tracking-[0.4em] uppercase mb-4"
        >
          Inspiring Exploration
        </motion.p>
        <motion.h1 
          initial={{ y: 30, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 1.2, delay: 0.7, ease: [0.16, 1, 0.3, 1] }}
          className="text-5xl md:text-8xl font-extralight text-white tracking-widest mb-12"
        >
          DISCOVER<br/>THE WILD.
        </motion.h1>
        <motion.div
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 1, delay: 1.2, ease: [0.16, 1, 0.3, 1] }}
        >
          <Link to="/dashboard" className="group relative px-10 py-4 overflow-hidden rounded-none border border-white/30 bg-black/20 backdrop-blur-md transition-all hover:bg-white/10 hover:border-white/60">
            <span className="relative z-10 text-white text-xs tracking-[0.2em] uppercase font-light">
              Initiate Engine
            </span>
          </Link>
        </motion.div>
      </div>
      
      <motion.div 
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 2, delay: 2 }}
        className="absolute bottom-10 w-full flex justify-center z-20"
      >
        <div className="w-[1px] h-12 bg-gradient-to-b from-white to-transparent"></div>
      </motion.div>
    </div>
  );
}

// ==========================================
// PAGE 2: THE LOGIN SCREEN
// ==========================================
function Login() {
  const navigate = useNavigate();
  const [isSignUp, setIsSignUp] = useState(false);
  const [formData, setFormData] = useState({ username: '', password: '', stamina: 'Intermediate' });
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');
    try {
      const response = await fetch('http://127.0.0.1:8000/api/token/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username: formData.username, password: formData.password }),
      });
      if (response.ok) {
        const data = await response.json();
        localStorage.setItem('access_token', data.access);
        localStorage.setItem('refresh_token', data.refresh);
        navigate('/dashboard');
      } else {
        setError('Invalid username or password. Please try again.');
      }
    } catch (err) {
      setError('Could not connect to the server. Is Django running?');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-900 flex flex-col justify-center py-12 sm:px-6 lg:px-8 relative overflow-hidden">
      <div className="absolute top-[-10%] right-[-5%] w-[40%] h-[40%] bg-emerald-600/10 blur-[100px] rounded-full pointer-events-none"></div>
      <div className="sm:mx-auto sm:w-full sm:max-w-md z-10">
        <h2 className="mt-6 text-center text-3xl font-extrabold text-white">
          {isSignUp ? 'Create your account' : 'Sign in to your account'}
        </h2>
        <p className="mt-2 text-center text-sm text-slate-400">
          Or <Link to="/" className="font-medium text-emerald-400 hover:text-emerald-300">return to the home page</Link>
        </p>
      </div>
      <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md z-10">
        <div className="bg-slate-800 py-8 px-4 shadow-2xl sm:rounded-2xl sm:px-10 border border-slate-700">
          <form className="space-y-6" onSubmit={handleSubmit}>
            <div>
              <label className="block text-sm font-medium text-slate-300">Username</label>
              <input type="text" required className="mt-1 appearance-none block w-full px-3 py-2 border border-slate-600 rounded-lg bg-slate-900 text-white focus:ring-emerald-500 focus:border-emerald-500 sm:text-sm" value={formData.username} onChange={(e) => setFormData({ ...formData, username: e.target.value })} />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-300">Password</label>
              <input type="password" required className="mt-1 appearance-none block w-full px-3 py-2 border border-slate-600 rounded-lg bg-slate-900 text-white focus:ring-emerald-500 focus:border-emerald-500 sm:text-sm" value={formData.password} onChange={(e) => setFormData({ ...formData, password: e.target.value })} />
            </div>
            {isSignUp && (
              <div>
                <label className="block text-sm font-medium text-slate-300 mb-2">Baseline Fitness Level</label>
                <select className="block w-full px-3 py-2 border-slate-600 bg-slate-900 text-white rounded-lg sm:text-sm" value={formData.stamina} onChange={(e) => setFormData({ ...formData, stamina: e.target.value })}>
                  <option>Beginner (Calibrates RL Agent for frequent rests)</option>
                  <option>Intermediate (Standard Pacing)</option>
                  <option>Advanced (Aggressive Pacing)</option>
                </select>
              </div>
            )}
            {error && <div className="text-red-400 text-sm bg-red-400/10 p-3 rounded-lg border border-red-400/20">{error}</div>}
            <button type="submit" disabled={isLoading} className="w-full py-2.5 px-4 border border-transparent rounded-lg shadow-sm text-sm font-medium text-white bg-emerald-600 hover:bg-emerald-500 disabled:opacity-50 transition-colors">
              {isLoading ? 'Authenticating...' : (isSignUp ? 'Create Account' : 'Sign In')}
            </button>
          </form>
          <div className="mt-6 text-center">
            <button onClick={() => setIsSignUp(!isSignUp)} className="text-sm font-medium text-slate-400 hover:text-emerald-400 transition-colors">
              {isSignUp ? 'Already have an account? Sign in' : "Don't have an account? Sign up"}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

// ==========================================
// PAGE 3: THE 3D MAP DASHBOARD
// ==========================================
function Dashboard() {
  const [trailData, setTrailData] = useState(null);
  const [selectedTrail, setSelectedTrail] = useState(null);
  const [isModalOpen, setIsModalOpen] = useState(false); 
  const [isAnalyzing, setIsAnalyzing] = useState(false); 
  const [lastFetchPos, setLastFetchPos] = useState({ lat: null, lng: null });

  const fetchTrails = (lat = null, lng = null) => {
    let url = 'http://127.0.0.1:8000/api/trails/';
    if (lat && lng) url += `?lat=${lat}&lng=${lng}`;
    fetch(url).then(res => res.json()).then(data => {
      const geojson = {
        type: 'FeatureCollection',
        features: data.map(trail => ({
          type: 'Feature',
          properties: { name: trail.name, hazard_weight: trail.cv_hazard_weight },
          geometry: trail.path 
        }))
      };
      setTrailData(geojson);
    }).catch(err => console.error("Could not fetch trails:", err));
  };

  useEffect(() => { fetchTrails(); }, []);

  const trailLayerStyle = useMemo(() => ({
    id: 'trail-lines',
    type: 'line',
    paint: {
      'line-width': 6,
      'line-color': ['interpolate', ['linear'], ['get', 'hazard_weight'], 1.0, '#2ecc71', 5.0, '#e74c3c'],
      'line-opacity': 0.8
    }
  }), []);

  const skyLayer = {
    id: 'sky',
    type: 'sky',
    paint: {
      'sky-type': 'atmosphere',
      'sky-atmosphere-sun': [0.0, 90.0],
      'sky-atmosphere-sun-intensity': 15
    }
  };

  return (
    <div className="h-screen w-screen bg-slate-900 text-white overflow-hidden relative">
      <Map
        initialViewState={{ longitude: -119.53, latitude: 37.73, zoom: 12, pitch: 75, bearing: 45 }}
        style={{ width: '100%', height: '100%' }}
        mapStyle="mapbox://styles/mapbox/satellite-streets-v12"
        mapboxAccessToken={import.meta.env.VITE_MAPBOX_TOKEN}
        interactiveLayerIds={['trail-lines']}
        terrain={{ source: 'mapbox-dem', exaggeration: 1.5 }}
        onClick={(e) => {
          if (e.features && e.features.length > 0) {
            setSelectedTrail({ feature: e.features[0], lngLat: e.lngLat });
          } else {
            setSelectedTrail(null);
          }
        }}
      >
        <Source id="mapbox-dem" type="raster-dem" url="mapbox://mapbox.mapbox-terrain-dem-v1" tileSize={512} maxzoom={14} />
        <Layer {...skyLayer} />
        <GeolocateControl 
          position="top-right"
          trackUserLocation={true}
          showUserHeading={true}
          onGeolocate={(e) => {
            const lat = e.coords.latitude;
            const lng = e.coords.longitude;
            const distMoved = Math.abs(lat - (lastFetchPos.lat || lat)) + Math.abs(lng - (lastFetchPos.lng || lng));
            if (lastFetchPos.lat === null || distMoved > 0.05) {
              fetchTrails(lat, lng);
              setLastFetchPos({ lat, lng });
            }
          }}
        />
        {trailData && (
          <Source id="trails" type="geojson" data={trailData}>
            <Layer {...trailLayerStyle} />
          </Source>
        )}
        {selectedTrail && (
          <Popup longitude={selectedTrail.lngLat.lng} latitude={selectedTrail.lngLat.lat} closeButton={false} closeOnClick={false} anchor="bottom" className="z-50">
            <div className="bg-slate-800 border border-slate-700 p-4 rounded-xl shadow-2xl min-w-[200px]">
              <div className="flex justify-between items-start mb-2">
                <h3 className="font-bold text-emerald-400 text-lg">{selectedTrail.feature.properties.name}</h3>
                <button onClick={() => setSelectedTrail(null)} className="text-slate-400 hover:text-white transition-colors">✕</button>
              </div>
              <div className="text-slate-300 text-sm mb-4">
                Current AI Hazard Weight: <span className="font-mono bg-slate-900 px-2 py-1 rounded text-emerald-300">{selectedTrail.feature.properties.hazard_weight}</span>
              </div>
              <button className="w-full bg-red-500/10 text-red-400 border border-red-500/50 hover:bg-red-500 hover:text-white transition-all py-2 rounded-lg text-sm font-semibold flex items-center justify-center gap-2" onClick={() => setIsModalOpen(true)}>
                Report AI Hazard
              </button>
            </div>
          </Popup>
        )}
      </Map>
      {isModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-sm">
          <div className="bg-slate-800 p-6 rounded-2xl w-96 shadow-2xl border border-slate-700">
            <h2 className="text-xl font-bold text-white mb-2">Simulate AI Detection</h2>
            <p className="text-sm text-slate-400 mb-6">Click below to simulate the PyTorch model detecting a hazard.</p>
            <div className="flex gap-3">
              <button className="flex-1 px-4 py-2 rounded-lg bg-slate-700 hover:bg-slate-600 text-white font-medium" onClick={() => setIsModalOpen(false)}>Cancel</button>
              <button className="flex-1 px-4 py-2 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white font-medium flex items-center justify-center" disabled={isAnalyzing} onClick={async () => {
                setIsAnalyzing(true);
                try {
                  const trailName = selectedTrail.feature.properties.name;
                  const response = await fetch(`http://127.0.0.1:8000/api/trails/${encodeURIComponent(trailName)}/hazard/`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ trigger: "simulate_hazard" })
                  });
                  if (response.ok) window.location.reload(); 
                } catch (err) {
                  console.error("Failed to reach Django:", err);
                } finally {
                  setIsAnalyzing(false);
                  setIsModalOpen(false);
                }
              }}>
                {isAnalyzing ? <span className="animate-pulse">Updating DB...</span> : 'Simulate AI Hazard'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

// ==========================================
// MASTER APP COMPONENT (THE ROUTER)
// ==========================================
export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Landing />} />
        <Route path="/login" element={<Login />} />
        <Route path="/dashboard" element={<Dashboard />} />
      </Routes>
    </BrowserRouter>
  );
}