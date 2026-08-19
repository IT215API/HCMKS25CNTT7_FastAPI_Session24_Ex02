from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="FlashMove Logistics API"
)

origins_whitelist = [
    "https://driver.flashmove.io",
    "https://hub.flashmove.io"
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins_whitelist,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=[
        "Content-Type",
        "X-Role-Identity"
    ]
)

ROLE_PERMISSIONS = {
    "/api/v1/orders/assign": ["DISPATCHER"],

    "/api/v1/orders/status": [
        "DISPATCHER",
        "DRIVER"
    ],

    "/api/v1/orders/track": [
        "DISPATCHER",
        "DRIVER",
        "CUSTOMER_SUPPORT"
    ]
}


@app.middleware("http")
async def role_permission_middleware(
    request: Request,
    call_next
):
    path = request.url.path

    if path in ROLE_PERMISSIONS:
        user_role = request.headers.get("X-Role-Identity")

        allowed_roles = ROLE_PERMISSIONS[path]

        if user_role not in allowed_roles:
            return JSONResponse(
                status_code=403,
                content={
                    "status": "Rejected",
                    "reason": "Unauthorized action for this role"
                }
            )

    response = await call_next(request)
    return response


# 4. API TEST
@app.get("/")
def home():
    return {
        "message": "FlashMove Logistics API is running"
    }


# POST: Gán đơn hàng
@app.post("/api/v1/orders/assign")
def assign_order():
    return {
        "message": "Order assigned successfully"
    }


# PATCH: Cập nhật trạng thái đơn hàng
@app.patch("/api/v1/orders/status")
def update_order_status():
    return {
        "message": "Order status updated successfully"
    }


# GET: Theo dõi đơn hàng
@app.get("/api/v1/orders/track")
def track_order():
    return {
        "message": "Order tracking information"
    }
