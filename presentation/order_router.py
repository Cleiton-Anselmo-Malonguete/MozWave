from fastapi import APIRouter, Depends, HTTPException
from domain.entities.User import User
from exceptions.order_exceptions import OrderNotFoundedError
from infrastructure.services.token_service import verify_token
from datalayer.sql.uow.order_uow import OrderSQLUOW
from datalayer.sql.uow.product_uow import ProductSQLUOW
from datalayer.sql.db_conection import get_session
from infrastructure.schemas.order_schema import GetOrderSchema, CreateOrderSchema, UpdateOrderStatusSchema, CancelOrderSchema
from services.order_services import get_order, get_user_orders, get_orders, create_order, update_order_status, cancel_order



order_router = APIRouter(prefix='/order', tags=['order'])



@order_router.post('/create')
def create_order_router(schema:CreateOrderSchema, user:User = Depends(verify_token)):
    session = get_session()
    order_uow = OrderSQLUOW(session=session)
    try:
        order = create_order(order_uow=order_uow, customer_id=user.id, customer_number=schema.customer_number, items=schema.items)
    except Exception as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    return order


@order_router.get('/get_order')
def get_order_router(schema:GetOrderSchema, user:User = Depends(verify_token)):
    session = get_session()
    order_uow = OrderSQLUOW(session=session)
    product_uow = ProductSQLUOW(session=session)
    try:
        order = get_order(order_uow=order_uow, product_uow=product_uow, order_id=schema.order_id)
    except OrderNotFoundedError as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    return order

@order_router.get('/get_orders')
def get_orders_router(user:User = Depends(verify_token)):
    session = get_session()
    order_uow = OrderSQLUOW(session=session)
    product_uow = ProductSQLUOW(session=session)
    try:
        orders = get_orders(order_uow=order_uow, product_uow=product_uow, user=user)
    except Exception as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    return orders


@order_router.get('/get_user_orders')
def get_user_orders_router(user:User = Depends(verify_token)):
    session = get_session()
    order_uow = OrderSQLUOW(session=session)
    product_uow = ProductSQLUOW(session=session)
    try:
        orders = get_user_orders(order_uow=order_uow, product_uow=product_uow, user_id=user.id)
    except Exception as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    return orders

@order_router.post('/update_status')
def update_order_status_router(schema:UpdateOrderStatusSchema, user:User = Depends(verify_token)):
    session = get_session()
    order_uow = OrderSQLUOW(session=session)
    try:
        order = update_order_status(order_uow=order_uow, order_id=schema.order_id, user=user, status=schema.status)
    except Exception as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    return order

@order_router.post('/cancel')
def cancel_order_router(schema:CancelOrderSchema, user:User = Depends(verify_token)):
    session = get_session()
    order_uow = OrderSQLUOW(session=session)
    try:
        order = cancel_order(order_uow=order_uow, order_id=schema.order_id)
    except Exception as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    return order

