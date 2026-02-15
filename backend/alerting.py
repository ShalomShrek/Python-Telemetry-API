from sqlalchemy.orm import Session
from models import Telemetry, Alert
from datetime import datetime
from croniter import croniter
from typing import cast


GRACE_SECONDS = 60


def check_missing_telemetry(db: Session):
    sources = db.query(Telemetry.source, Telemetry.schedule).distinct().all()  #query distinct sources and schedules from telemetry records
    now = datetime.utcnow()


    for source, schedule in sources:
        itr = croniter(schedule, now)
        expected = itr.get_prev(datetime)



        last = (#sorts telemetry records for this source by timestamp and gets the most recent one
            db.query(Telemetry)
            .filter(Telemetry.source == source)
            .order_by(Telemetry.ts.desc())
            .first()
        )

        if last is None: #no telemetry records for this source
            continue

        last_seen = cast(datetime, last.ts)
        if (now - last_seen) > (now - expected):#creates alert if the last seen telemetry is older than the expected time minus a grace period
            exists = (
                db.query(Alert)
                .filter(
                Alert.source == source,
                Alert.schedule == schedule,
                Alert.created_at > expected
            )
            .first()
        )


            if not exists:
                alert = Alert(
                    source=source,
                    schedule=schedule,
                    message=f"Missing telemetry for {source} expected at {expected}"
                )
                db.add(alert)
                db.commit()