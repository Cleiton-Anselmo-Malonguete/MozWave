from domain.entities.User import User
from interfaces.abstract_uow.abstract_user_uow import AbstractUserUOW
from interfaces.hash_interface import HashInterface
from uuid import uuid4
from datetime import datetime
from exceptions.user_exceptions import InvalidNumberError, UserAlreadyExitError, UserNotFoundedError, InvalidPasswordError


def create_user(user_uow:AbstractUserUOW,hash:HashInterface, name, number, password)->User:
    hashed_password = hash.hash_password(password)
    user = User(
        name=name,
        number=number,
        password=hashed_password,
        id=str(uuid4()),
        created_at=datetime.now()
    )
    with user_uow:
        res = user_uow.user.get_user_by_number(user_number=number)
        if res:
            raise UserAlreadyExitError('O numero ja foi cadastrado')

        if user.is_valid_number(number) is False:
            raise InvalidNumberError('numero de telefone invalido')

        user_uow.user.save(user=user)
        return user

def create_user_admin(user_uow:AbstractUserUOW,hash:HashInterface, name, number, password)->User:
    hashed_password = hash.hash_password(password)
    user = User(
        name=name,
        number=number,
        password=hashed_password,
        id=str(uuid4()),
        created_at=datetime.now(),
        type='admin'
    )
    with user_uow:
        res = user_uow.user.get_user_by_number(user_number=number)
        if res:
            raise UserAlreadyExitError('O numero ja foi cadastrado')

        if user.is_valid_number(user.number) is False:
            raise InvalidNumberError('numero de telefone invalido')

        user_uow.user.save(user=user)
        return user

def login(user_uow:AbstractUserUOW, hash:HashInterface, number, password)->User:
    with user_uow:
        user = user_uow.user.get_user_by_number(user_number=number)
        if not user:
            raise UserNotFoundedError('O numero de celular ainda nao foi registrado')

        if not hash.verify_password(password, user.password):
            raise InvalidPasswordError('Palavra-passe incorreta!')
    return user