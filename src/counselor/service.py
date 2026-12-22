from typing import Any
from src.dbconfig import supabase_client

async def get_all_counselors():

    try:
        response = supabase_client.table("counseller_profiles").select("*").execute()
        return response.data

    except Exception as e:

        print(e)


ARRAY_COLUMNS = {"specialist_programs", "languages", "qualifications_training"}

async def update_counselor_data(psychologistId: str, col_name: str, data: Any):
    try:
        if col_name == "metrics":
            existing = await (
                supabase_client.table("counseller_profiles")
                .select(col_name)
                .eq("id", psychologistId)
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
