from fastapi import APIRouter,HTTPException
from src.counselor.service import get_all_counselors , update_counselor_data,get_counselors_availability
from src.counselor.schema import CounselorUpdateRequest
router = APIRouter(prefix="/conselor", tags=["Conselors"])

@router.get("/get-conselors")
def get_conselors():
    return get_all_counselors()

@router.put("/update-counselor")
async def update_counselor_endpoint(payload: CounselorUpdateRequest):
    result = await update_counselor_data(
        psychologistId=payload.psychologistId,
        col_name=payload.col_name,
        data=payload.data
    )
    
    if result is None:
        raise HTTPException(status_code=400, detail="Failed to update counselor data")
        
    return {"status": "success", "data": result}

@router.get("/get-conselor")
async def get_conselor_availability_data(conselor_id):
    return await get_counselors_availability(conselor_id)
