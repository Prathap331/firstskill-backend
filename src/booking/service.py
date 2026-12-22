from src.dbconfig import supabase_client
from src.booking.schemas import BookingSession
from fastapi import HTTPException

def create_booking(req:BookingSession) -> dict:
    
    print(req)
       
    supabase_client.table("bookings").insert({
        "help_with": req.HelpWith,
        "user_about": req.about.model_dump(),
        "time" : req.time.model_dump(),
        "psychologist" : req.psychologist.model_dump(),
        "psychologist_id" : req.psychologist_id,
        "user_id": req.userId
    }).execute()

    profile_res = (
        supabase_client.table("user_profiles")
        .select("bookings")
        .eq("id", req.userId)  
        .single()
        .execute()
    )

    if not profile_res.data:
        return HTTPException(status_code=404, detail="User profile not found")

    existing_bookings = profile_res.data.get("bookings") or []

    existing_bookings.append({
        "help_with": req.HelpWith,
        "user_about": req.about,
        "time" : req.time,
        "psychologist" : req.psychologist,
        "psychologist_id" : req.psychologist_id,
        "user_id": req.userId
    })

    supabase_client.table("user_profiles").update({
        "bookings": existing_bookings
    }).eq("id", req.userId).execute()


    return {
         "ok" : True,
         "time" : req.time,
         "userId" : req.userId,
         "psychologistId" : req.psychologist_id
    }

