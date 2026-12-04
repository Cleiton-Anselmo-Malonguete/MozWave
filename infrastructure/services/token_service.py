from jose import jwt, JWTError
from config import SECRET_KEY, ALGORITHM
from datalayer.sql.uow.user_uow import UserSQLUOW
from datalayer.sql.db_conection import get_session
from fastapi import Depends, HTTPException
from uuid import uuid4
from datetime import timedelta, timezone, datetime
from fastapi.security import OAuth2PasswordBearer

auth_schema= OAuth2PasswordBearer(tokenUrl='/auth/login')

def create_token(user_id:uuid4, duration=timedelta(days=7)):
    exp_date = datetime.now(timezone.utc) + duration
    dict_info = {
        'sub':str(user_id),
        'exp_date':str(exp_date)
    }
    acess_token = jwt.encode(dict_info, SECRET_KEY,ALGORITHM)
    return acess_token

def verify_token(token:str = Depends(auth_schema)):
    try:
        payload = jwt.decode(token, SECRET_KEY, ALGORITHM)
        user_id = payload.get('sub')
    except JWTError:
        raise HTTPException(status_code=401, detail='Could not validate credentials')
    uow = UserSQLUOW(session=get_session())
    with uow:
        user = uow.user.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=400, detail='Usuario invalido')
    return user