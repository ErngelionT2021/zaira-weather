import os
import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()
DB = os.environ["DATABASE_URL"]
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/forecasts")
def get_forecasts():
    with psycopg.connect(DB) as conn:
        rows = conn.execute(
            "SELECT forecast_date, rain_mm, rain_chance FROM forecasts ORDER BY forecast_date DESC LIMIT 14"
        ).fetchall()
        return [{"date": row[0], "rain_mm": row[1], "rain_chance": row[2]} for row in rows]

class Observation(BaseModel):
    date: str
    rained: bool

@app.post("/observations")
def save_observation(obs: Observation):
    with psycopg.connect(DB) as conn:
        conn.execute("""
            INSERT INTO observations (obs_date, rained) VALUES (%s, %s)
            ON CONFLICT (obs_date) DO UPDATE SET rained = EXCLUDED.rained
        """, (obs.date, obs.rained))
    return {"message": "Observation saved successfully."}