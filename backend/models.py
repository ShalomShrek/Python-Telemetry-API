from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON
from datetime import datetime
from database import Base


class Telemetry(Base): # telemetry data model representing incoming telemetry records, with fields for source, result, schedule, optional data, timestamp, and received time.
    __tablename__ = "telemetry"


    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, index=True)
    result = Column(Boolean)
    schedule = Column(String)
    data = Column(JSON)
    ts = Column(DateTime)
    received_at = Column(DateTime, default=datetime.utcnow)


class Alert(Base): # alert data model representing generated alerts for missing telemetry, with fields for source, schedule, message, and creation time.
    __tablename__ = "alerts"


    id = Column(Integer, primary_key=True)
    source = Column(String, index=True)
    schedule = Column(String)
    message = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)