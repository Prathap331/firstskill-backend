from typing import Any
from src.dbconfig import supabase_client
from fastapi import HTTPException

async def get_all_counselors():

    try:
        response = supabase_client.table("counseller_profiles").select("*").execute()
        return response.data

    except Exception as e:
        print(e)



async def get_counselors_availability(counselor_id:str):

    try: 
        response = (
            supabase_client.table("counseller_profiles")
            .select("Availability, bookings") 
            .eq("user_id", counselor_id)
            .execute()
        )

        if not response.data:
            raise HTTPException(status_code=404, detail="Counsellor profile not found")

        row = response.data[0]
        bookings = row.get("bookings") or []
        availability = row.get("Availability") or []

        if isinstance(availability, dict):
            availability = [availability]
        if isinstance(bookings, dict):
            bookings = [bookings]

        booked_ids = {b["id"] for b in bookings if isinstance(b, dict) and "id" in b}

        unbooked_slots = [
            slot for slot in availability
            if isinstance(slot, dict) and slot.get("id") not in booked_ids
        ]

        return unbooked_slots


    except Exception as e:
        print(e)












ARRAY_COLUMNS = {"specialist_programs", "languages", "qualifications_training"}

async def update_counselor_data(psychologistId: str, col_name: str, data: Any):
    try:
        if col_name == "metrics":
            existing = await (
                supabase_client.table("counseller_profiles")
                .select(col_name)
                .eq("user_id", psychologistId)
                .single()
                .execute()
            )
            current_value = existing.data.get(col_name)
            current_dict = current_value if isinstance(current_value, dict) else {}

            if isinstance(data, dict):
                updated_value = {**current_dict, **data}
            else:
                raise ValueError("Data for 'metrics' must be a dictionary.")

        elif col_name in ARRAY_COLUMNS:
            existing = await (
                supabase_client.table("counseller_profiles")
                .select(col_name)
                .eq("id", psychologistId)
                .single()
                .execute()
            )
            current_value = existing.data.get(col_name)
            current_list = current_value if isinstance(current_value, list) else []

            if isinstance(data, list):
                current_list.extend(data)
            else:
                current_list.append(data)

            updated_value = list(dict.fromkeys(current_list))

        else:
            updated_value = data

        response = await (
            supabase_client.table("counseller_profiles")
            .update({col_name: updated_value})
            .eq("id", psychologistId)
            .execute()
        )
        return response.data

    except Exception as e:
        print(f"Error updating {col_name}: {e}")
        return None
