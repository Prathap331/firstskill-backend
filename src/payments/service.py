import os
import json
import razorpay
from src.dbconfig import supabase_client
from dotenv import load_dotenv
from fastapi import HTTPException
from src.payments.schemas import CreateOrderRequest

load_dotenv()

rzp = razorpay.Client(auth=(os.environ.get("RAZORPAY_KEY_ID"), os.environ.get("RAZORPAY_KEY_SECRET")))

WEBHOOK_SECRET = os.environ.get("RAZORPAY_WEBHOOK_SECRET")

def create_order(req:CreateOrderRequest):
   
    print("creating order...")
   
    amount = int(round(req.amount * 100))

    if amount < 100:
        raise HTTPException(
            status_code=400,
            detail="Minimum payment amount is ₹1"
        )


    rzp_order = rzp.order.create({"amount": amount , "currency": "INR","payment_capture": 1})
   
    supabase_client.table("payments").insert({
        "order_id": rzp_order["id"],
        "user_id": req.userId,
        "amount": amount,
        "currency": "INR",
        "status": "created"
    }).execute()

    return {
        "order_id": rzp_order["id"],
        "amount": rzp_order["amount"],
        "currency": rzp_order["currency"],
        "status": "created"
    }


async def rzp_hook(raw_body: str, signature: str)->dict:
    try:
        rzp.utility.verify_webhook_signature(raw_body, signature, WEBHOOK_SECRET)
    except razorpay.errors.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid Razorpay webhook signature")

    payload = json.loads(raw_body)
    event = payload.get("event")

    if event == "payment.captured":
        payment_entity = payload["payload"]["payment"]["entity"]
        order_id = payment_entity["order_id"]
        payment_id = payment_entity["id"]

        supabase_client.table("payments").update({
            "status": "paid",
            "payment_id": payment_id
        }).eq("order_id", order_id).execute()

    return {"ok": True}