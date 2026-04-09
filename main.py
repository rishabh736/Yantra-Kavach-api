from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone

app = FastAPI(title="Yantra Kavach API")

# Enable CORS for your future React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "status": "online", 
        "message": "Yantra Kavach Edge Node API is live on Vercel."
    }

@app.get("/api/machine-health")
async def get_machine_health():
    # Dynamically grabbing the current time to show it's updating
    current_time = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    
    return {
        "machine_id": "Yantra-01",
        "status": "Operational",
        "temperature": 45.5,
        "vibration_score": 0.004,
        "current": 12.4,
        "voltage": 415.0,
        "sound": 75.2,
        "last_updated": current_time
    }

# This block is only used when you run it locally on your computer
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
