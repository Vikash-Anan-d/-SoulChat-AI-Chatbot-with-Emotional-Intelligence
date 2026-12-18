"""SoulChat Next API prototype. In-memory only; NOT production storage."""
from datetime import date
from typing import Literal
from uuid import uuid4
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="SoulChat Next", version="0.1.0")
# Ephemeral demo storage. Restarting the server erases all records.
checkins: dict[str, list[dict]] = {}
consents: set[str] = set()

class Consent(BaseModel):
    user_id: str = Field(min_length=1, max_length=100)
    agreed: bool

class Checkin(BaseModel):
    user_id: str = Field(min_length=1, max_length=100)
    mood: Literal["great", "good", "okay", "low", "anxious"]
    energy: int = Field(ge=1, le=5)
    interests: list[str] = Field(default_factory=list, max_length=10)
    day: date

@app.get("/health")
def health():
    return {"status": "ok", "version": "0.1.0"}

@app.post("/consent")
def set_consent(data: Consent):
    if data.agreed:
        consents.add(data.user_id)
    else:
        consents.discard(data.user_id)
        checkins.pop(data.user_id, None)
    return {"consent": data.user_id in consents}

@app.post("/checkins", status_code=201)
def add_checkin(data: Checkin):
    if data.user_id not in consents:
        raise HTTPException(403, "Consent required")
    records = checkins.setdefault(data.user_id, [])
    if any(x["day"] == data.day.isoformat() for x in records):
        raise HTTPException(409, "Check-in already exists for this day")
    record = {"id": str(uuid4()), **data.model_dump(mode="json")}
    records.append(record)
    return record

@app.get("/insights/{user_id}")
def insights(user_id: str):
    if user_id not in consents:
        raise HTTPException(403, "Consent required")
    records = sorted(checkins.get(user_id, []), key=lambda x: x["day"])
    if len(records) < 5:
        return {"ready": False, "days_recorded": len(records),
                "message": "Five distinct daily check-ins are needed for personalized insights."}
    recent = records[-5:]
    moods = [x["mood"] for x in recent]
    interests = sorted({i.strip().lower() for x in recent for i in x["interests"] if i.strip()})
    low_days = sum(m in ("low", "anxious") for m in moods)
    suggestions = ["Try a short walk or a creative break", "Choose a group based on your stated interests"]
    if low_days >= 3:
        suggestions.insert(0, "Consider talking with someone you trust")
    return {"ready": True, "days_recorded": len(records),
            "mood_counts": {m: moods.count(m) for m in sorted(set(moods))},
            "interests": interests, "suggestions": suggestions,
            "disclaimer": "Self-reported patterns only; not a diagnosis or psychological classification."}

@app.delete("/users/{user_id}/data")
def delete_data(user_id: str):
    checkins.pop(user_id, None)
    consents.discard(user_id)
    return {"deleted": True}
