from src.dbconfig import supabase_client
from src.booking.schemas import BookingSession
from fastapi import HTTPException
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
GOOGLE_REFRESH_TOKEN = os.getenv("GOOGLE_REFRESH_TOKEN")

def add_to_google_calendar(
    from_time: str,
    to_time: str,
    summary: str,
    description: str,
    user_email: str
) -> str:

    creds = Credentials(
        token=None,
        refresh_token=GOOGLE_REFRESH_TOKEN,
        token_uri="https://oauth2.googleapis.com/token",
        client_id=GOOGLE_CLIENT_ID,
        client_secret=GOOGLE_CLIENT_SECRET,
        scopes=["https://www.googleapis.com/auth/calendar.events"],
    )

    service = build(
        "calendar",
        "v3",
        credentials=creds,
        cache_discovery=False
    )

    event = {
        "summary": summary,
        "description": description,
        "start": {
            "dateTime": from_time,
        },
        "end": {
            "dateTime": to_time,
        },
        "attendees": [
            {"email": user_email}
        ],
    }

    created_event = service.events().insert(
        calendarId="primary",
        body=event,
        sendUpdates="all"
    ).execute()

    return created_event.get("htmlLink")

def create_booking(req: BookingSession) -> dict:
    profile_res = (
        supabase_client.table("user_profiles")
        .select("bookings, email")
        .eq("id", req.user_id)
        .single()
        .execute()
    )

    if not profile_res.data:
        raise HTTPException(status_code=404, detail="User profile not found")

    user_email = profile_res.data.get("email")
    if not user_email:
        raise HTTPException(status_code=400, detail="User email not found in profile")

    counseller_res = (
        supabase_client.table("counseller_profiles")
        .select("bookings")
        .eq("user_id", req.psychologist_id)
        .single()
        .execute()
    )

    if not counseller_res.data:
        raise HTTPException(status_code=404, detail="Counsellor profile not found")

    # calendar_link = add_to_google_calendar(
    #     from_time=req.time.from_time,
    #     to_time=req.time.to_time,
    #     summary=f"Counseling Session: {req.HelpWith}",
    #     description=f"User ID: {req.user_id} | Topic: {req.HelpWith}",
    #     user_email=user_email
    # )

    supabase_client.table("bookings").insert({
        "help_with": req.HelpWith,
        "user_about": req.about.model_dump(),
        "time": req.time.model_dump(),
        "psychologist": req.psychologist.model_dump(),
        "psychologist_id": req.psychologist_id,
        "user_id": req.user_id
    }).execute()

    counseller_existing_bookings = counseller_res.data.get("bookings") or []
    counseller_existing_bookings.append(req.time.model_dump())

    supabase_client.table("counseller_profiles").update({
        "bookings": counseller_existing_bookings
    }).eq("user_id", req.psychologist_id).execute()

    existing_bookings = profile_res.data.get("bookings") or []
    existing_bookings.append({
        "help_with": req.HelpWith,
        "user_about": req.about.model_dump(),
        "time": req.time.model_dump(),
        "psychologist": req.psychologist.model_dump(),
        "psychologist_id": req.psychologist_id,
        "user_id": req.user_id
    })

    supabase_client.table("user_profiles").update({
        "bookings": existing_bookings
    }).eq("id", req.user_id).execute()

    return {
        "ok": True,
        "time": req.time,
        "userId": req.user_id,
        "psychologistId": req.psychologist_id,
        # "calendarLink": calendar_link
    }
