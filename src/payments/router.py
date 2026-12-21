from fastapi import APIRouter,Request
from src.payments.schemas import CreateOrderRequest
from src.payments.service import create_order,rzp_hook

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/create-order")
def create_payment_order(payload: CreateOrderRequest):
    return create_order(amount=payload.amount, userId=payload.userId)


@router.post("/webhook")
async def razorpay_webhook(request: Request):
    raw_body = (await request.body()).decode("utf-8")
    signature = request.headers.get("X-Razorpay-Signature", "")
    return rzp_hook(raw_body=raw_body, signature=signature)
