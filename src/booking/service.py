from src.dbconfig import supabase_client
from src.booking.schemas import BookingSession
from fastapi import HTTPException

def create_booking(req:BookingSession) -> dict:
    
    supabase_client.table("bookings").insert({
        "help_with": req.HelpWith,
        "user_about": req.about.model_dump(),
        "time" : req.time.model_dump(),
        "psychologist" : req.psychologist.model_dump(),
        "psychologist_id" : req.psychologist_id,
        "user_id": req.user_id
    }).execute()

    profile_res = (
        supabase_client.table("user_profiles")
        .select("bookings")
        .eq("id", req.user_id)  
        .single()
        .execute()
    )

    counseller_res = (
        supabase_client.table("counseller_profiles")
        .select("bookings")
        .eq("user_id", req.psychologist_id)  
        .single()
        .execute()
    )

    if not counseller_res.data:
        raise HTTPException(status_code=404, detail="Counsellor profile not found")

    counseller_existing_bookings = counseller_res.data.get("bookings") or []

    counseller_existing_bookings.append(req.time.model_dump())

    supabase_client.table("counseller_profiles").update({"bookings": counseller_existing_bookings}).eq("user_id", req.psychologist_id).execute()

    if not profile_res.data:
        return HTTPException(status_code=404, detail="User profile not found")

    existing_bookings = profile_res.data.get("bookings") or []

    existing_bookings.append({
        "help_with": req.HelpWith,
        "user_about": req.about.model_dump(),
        "time" : req.time.model_dump(),
        "psychologist" : req.psychologist.model_dump(),
        "psychologist_id" : req.psychologist_id,
        "user_id": req.user_id
    })

    supabase_client.table("user_profiles").update({
        "bookings": existing_bookings
    }).eq("id", req.user_id).execute()

    return {
         "ok" : True,
         "time" : req.time,
         "userId" : req.user_id,
         "psychologistId" : req.psychologist_id
    }

