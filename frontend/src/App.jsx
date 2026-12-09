import { useEffect, useState } from "react";

const API = "https://zaira-weather-api.onrender.com";

export default function App() {
  const [forecast, setForecast] = useState(null);
  const [message, setMessage] = useState("");

  useEffect(() => {
    fetch(`${API}/forecasts`)
      .then((res) => res.json())
      .then((data) => setForecast(data[0]))
      .catch(() => setMessage("Couldn't load the forecast"));
  }, []);

  function report(rained) {
    fetch(`${API}/observations`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ date: forecast.date, rained }),
    })
      .then((res) => res.json())
      .then((data) => setMessage(data.message || "Saved!"))
      .catch(() => setMessage("Couldn't save, try again"));
  }

  if (!forecast) return <p style={{ padding: 20 }}>{message || "Loading..."}</p>;

  return (
    <div style={{ padding: 20, fontFamily: "sans-serif", textAlign: "center" }}>
      <h1>Zaira Weather</h1>
      <p>Forecast for {forecast.date}</p>
      <h2>{forecast.rain_mm} mm · {forecast.rain_chance}% chance</h2>

      <p>Did it rain on this day?</p>
      <button onClick={() => report(true)} style={{ fontSize: 20, margin: 8, padding: "12px 24px" }}>
        🌧️ It rained
      </button>
      <button onClick={() => report(false)} style={{ fontSize: 20, margin: 8, padding: "12px 24px" }}>
        ☀️ No rain
      </button>

      {message && <p>{message}</p>}
    </div>
  );
}