from fastapi import APIRouter
from src.booking.schemas import BookingSession
from src.booking.service import create_booking

router = APIRouter(prefix="/bookings", tags=["Bookings"])

@router.post("/create_booking")
def create_bookings(payload:BookingSession):
    return create_booking(payload)
