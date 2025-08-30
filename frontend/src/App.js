import "leaflet/dist/leaflet.css";
import { useEffect, useState } from "react";
import { Circle, MapContainer, Popup, TileLayer } from "react-leaflet";
import "./App.css";

function App() {
  const [alerts, setAlerts] = useState([]);
  const [counts, setCounts] = useState({ watch: 0, warning: 0, emergency: 0 });

  // Fetch anomalies from backend
  const fetchAlerts = async () => {
    try {
      const response = await fetch("http://127.0.0.1:8000/anomalies");
      const data = await response.json();
      setAlerts(data);

      // Count severities for summary
      const severityCount = { watch: 0, warning: 0, emergency: 0 };
      data.forEach((alert) => {
        if (alert.severity === "Watch") severityCount.watch++;
        if (alert.severity === "Warning") severityCount.warning++;
        if (alert.severity === "Emergency") severityCount.emergency++;
      });
      setCounts(severityCount);
    } catch (error) {
      console.error("Error fetching alerts:", error);
    }
  };

  useEffect(() => {
    fetchAlerts(); // First load
    const interval = setInterval(fetchAlerts, 10000); // Refresh every 10 sec
    return () => clearInterval(interval);
  }, []);

  // Severity-based styles
  const severityColors = {
    Watch: "yellow",
    Warning: "orange",
    Emergency: "red",
  };

  const severityRadius = {
    Watch: 15000,
    Warning: 20000,
    Emergency: 25000,
  };

  return (
    <div style={{ height: "100vh", width: "100%" }}>
      {/* 🔹 Dashboard Summary */}
      <div
        style={{
          position: "absolute",
          top: "10px",
          left: "50%",
          transform: "translateX(-50%)",
          zIndex: 1000,
          background: "white",
          padding: "10px 20px",
          borderRadius: "8px",
          boxShadow: "0 2px 6px rgba(0,0,0,0.3)",
          fontWeight: "bold",
        }}
      >
        🌊 Alerts: 🟡 {counts.watch} | 🟠 {counts.warning} | 🔴 {counts.emergency}
      </div>

      {/* Map */}
      <MapContainer
        center={[15, 80]}
        zoom={5}
        style={{ height: "100%", width: "100%" }}
      >
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {/* Alert circles */}
        {alerts.map((alert, idx) => (
          <Circle
            key={idx}
            center={[alert.lat, alert.lon]}
            radius={severityRadius[alert.severity] || 5000}
            pathOptions={{ color: severityColors[alert.severity], fillOpacity: 1.0 }}
          >
            <Popup>
              <b>⚠️ {alert.severity}</b> <br />
              🌍 Location: [{alert.lat}, {alert.lon}] <br />
              📊 Anomaly: {alert.value.toFixed(2)} <br />
              ⏰ Time: {new Date(alert.timestamp).toLocaleString()}
            </Popup>
          </Circle>
        ))}
      </MapContainer>
    </div>
  );
}

export default App;
