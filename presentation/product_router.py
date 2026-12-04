from fastapi import APIRouter, Depends, HTTPException
from domain.entities.User import User
from exceptions.product_exceptions import ProductNotFoundedError
from infrastructure.services.token_service import verify_token
from infrastructure.schemas.product_schemas import GetProductSchema, CreateProductSchema, UpdateProductStatusSchema, UpdateProductPriceSchema, SearchProductSchema
from datalayer.sql.uow.product_uow import ProductSQLUOW
from datalayer.sql.db_conection import get_session
from services.product_services import create_product, get_product, get_products, update_product_price, update_product_status, get_products_to_feed, search_product

product_router = APIRouter(prefix='/product', tags=['product'])


@product_router.post('/create')
async def create_product_router(schema:CreateProductSchema, user:User = Depends(verify_token)):
    uow = ProductSQLUOW(session=get_session())
    try:
        product = create_product(product_uow=uow, user=user, name=schema.name, price=schema.price, brand=schema.brand, description=schema.description, category=schema.category, product_photo=schema.product_photo)
    except Exception as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    return {
        'msg':'Produto criado com sucesso',
        'ID': product.id
    }

@product_router.post('/update/price')
async def update_product_router(schema:UpdateProductPriceSchema, user:User = Depends(verify_token)):
    uow = ProductSQLUOW(session=get_session())
    try:
        product = update_product_price(product_uow=uow, user=user, product_id=schema.product_id, price=schema.price)
    except ProductNotFoundedError as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    return {
        'msg':'preco do produto actualizado com sucesso',
        'product': product
    }


@product_router.post('/update/status')
async def update_product_router(schema:UpdateProductStatusSchema, user:User = Depends(verify_token)):
    uow = ProductSQLUOW(session=get_session())
    try:
        product = update_product_status(product_uow=uow, user=user, product_id=schema.product_id, status=schema.status)
    except ProductNotFoundedError as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    return {
        'msg':'Status do produto actualizado com sucesso',
        'product': product
    }

@product_router.post('/product')
async def get_product_router(schema:GetProductSchema, user:User = Depends(verify_token)):
    uow = ProductSQLUOW(session=get_session())
    try:
        product = get_product(product_uow=uow, user=user, product_id=schema.product_id)
    except ProductNotFoundedError as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    return product

@product_router.post('/search_product')
async def search_product_router(schema:SearchProductSchema, user:User = Depends(verify_token)):
    uow = ProductSQLUOW(session=get_session())
    try:
        product = search_product(product_uow=uow, user=user, product_name=schema.product_name)
    except ProductNotFoundedError as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    return product

@product_router.get('/products')
async def get_product_router(user:User = Depends(verify_token)):
    uow = ProductSQLUOW(session=get_session())
    try:
        products = get_products(product_uow=uow, user=user)
    except Exception as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    return products

@product_router.get('/products_feed')
async def get_product_router(user:User = Depends(verify_token)):
    uow = ProductSQLUOW(session=get_session())
    try:
        products = get_products_to_feed(product_uow=uow, user=user)
    except Exception as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    return products
  