from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.booking.router import router as  booking_router
from src.payments.router import router as payments_router
from src.counselor.router import router as counselor_router

app = FastAPI()

origins = [
    "https://firstskill.in",
    "https://www.firstskill.in",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(booking_router)

app.include_router(payments_router)

app.include_router(counselor_router)

@app.get("/")
async def root():
    return {"message": "running..."}