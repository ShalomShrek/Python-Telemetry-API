from pydantic import BaseModel
from datetime import datetime
from typing import Any, Optional


class TelemetryCreate(BaseModel): #defines the expected structure of incoming telemetry data, including source, result, schedule, optional data, and timestamp.
    source: str
    result: bool
    schedule: str
    data: Optional[Any] = None
    ts: datetime


class TelemetryOut(TelemetryCreate):# extends the TelemetryCreate model to include additional fields for the telemetry record's unique identifier and the time it was received by the backend.
    id: int
    received_at: datetime


    class Config:
        orm_mode = True


class AlertOut(BaseModel): #defines the structure of alert data that will be sent to the frontend, including source, schedule, message, and creation time.
    id: int
    source: str
    schedule: str
    message: str
    created_at: datetime


class Config:
    orm_mode = True