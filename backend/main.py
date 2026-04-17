from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from apscheduler.schedulers.background import BackgroundScheduler
from database import SessionLocal, engine
from models import Base, Telemetry, Alert
from schemas import TelemetryCreate
from alerting import check_missing_telemetry
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)


app = FastAPI(title="Telemetry API")

app.add_middleware(#configures CORS middleware to allow requests from the frontend application running on http://localhost:5173, enabling cross-origin communication between the frontend and backend.
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

scheduler = BackgroundScheduler()




def get_db():#dependency function to provide a database session for each request, ensuring proper cleanup after the request is processed.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")#starts the background scheduler when the application starts, which will periodically check for missing telemetry data and generate alerts as needed.
def start_scheduler():
    scheduler.add_job(
        lambda: check_missing_telemetry(SessionLocal()),
        "interval",
        minutes=1
    )
    scheduler.start()


@app.post("/api/telemetry")#endpoint to ingest telemetry data, which creates a new telemetry record in the database based on the incoming payload.
def ingest(payload: TelemetryCreate, db: Session = Depends(get_db)):
    record = Telemetry(**payload.dict())
    db.add(record)
    db.commit()
    return {"status": "ok"}


@app.get("/api/telemetry")#endpoint to retrieve all telemetry records, ordered by timestamp in descending order.
def list_telemetry(db: Session = Depends(get_db)):
    return db.query(Telemetry).order_by(Telemetry.ts.desc()).all()


@app.get("/api/alerts") #endpoint to retrieve generated alerts, ordered by creation time in descending order.
def list_alerts(db: Session = Depends(get_db)):
    return db.query(Alert).order_by(Alert.created_at.desc()).all()

@app.delete("/api/alerts/{alert_id}") #endpoint to delete a specific alert by its ID, allowing users to manage and remove alerts as needed.
def delete_alert(alert_id: int, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if alert:
        db.delete(alert)
        db.commit()
        return {"status": "deleted"}
    return {"status": "not found"}