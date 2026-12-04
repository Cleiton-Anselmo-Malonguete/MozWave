from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

origins = ["*"]
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

from presentation.order_router import order_router
from presentation.product_router import product_router
from presentation.user_router import auth_router

app.include_router(order_router)
app.include_router(product_router)
app.include_router(auth_router)
