from fastapi import APIRouter, Depends, HTTPException
from infrastructure.schemas.user_schemas import CreateUserSchema, LoginSchema, UserResponseSchema
from datalayer.sql.db_conection import get_session
from services.user_services import create_user, create_user_admin, login
from datalayer.sql.uow.user_uow import UserSQLUOW
from infrastructure.services.hash import Hash
from infrastructure.services.token_service import create_token
from exceptions.user_exceptions import InvalidPasswordError, UserAlreadyExitError, UserNotFoundedError
from infrastructure.services.token_service import verify_token
from domain.entities.User import User



auth_router = APIRouter(prefix='/auth', tags=['auth'])

@auth_router.get('/')
async def index():
    return {'mensagen':'Bem-vindo'}

@auth_router.post('/register')
async def register(schema:CreateUserSchema):
    try:
        user = create_user(
            user_uow=UserSQLUOW(session=get_session()), hash=Hash(), name=schema.name,number = schema.number,password= schema.password
        )
    except UserAlreadyExitError as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    acess_token = create_token(user.id)
    
    return {'msg':'Usuario criado com sucesso!','acess_token':acess_token}


@auth_router.post('/register_admin')
async def register_admin(schema:CreateUserSchema):
    try:
        user = create_user_admin(
            user_uow=UserSQLUOW(session=get_session()), hash=Hash(), name=schema.name,number = schema.number,password= schema.password
        )
    except UserAlreadyExitError as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    acess_token = create_token(user.id)
    
    return {'msg':'Usuario criado com sucesso!','acess_token':acess_token}


@auth_router.post('/login')
async def userlogin(schema:LoginSchema):
    session = get_session()
    uow = UserSQLUOW(session=session)
    try:
        user = login(user_uow=uow, hash=Hash(), number= schema.number, password=schema.password)
    except (UserNotFoundedError, InvalidPasswordError) as erro:
        raise HTTPException(status_code=400, detail=str(erro))
    
    acess_token = create_token(user.id)
    
    return {
        'msg':'login bem sucedido',
        'acess_token':acess_token
    }

@auth_router.get('/user_profile', response_model=UserResponseSchema)
async def user_profile(user:User = Depends(verify_token)):
    return user