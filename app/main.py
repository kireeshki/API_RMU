from fastapi import FastAPI, Depends
from pydantic import BaseModel
from typing import Optional
from app.database import async_session_maker
from app.hotels.models import Hotels
from sqlalchemy import select

app = FastAPI(title="firstapi")


@app.get("/RMU")
class User(BaseModel):
    id: int
    name: str
    password: str


def test():
    return "Первый эндпойнт"


@app.post("/RMU/add", response_model=User)
def test_add(user: User):
    new_user = {
        "id": user.id,
        "name": user.name,
        "password": user.password,
    }
    return new_user


@app.post("/RMU/{number}")
def test_add(number: int):
    return number


@app.get("/RMU/testD")
def testD(
    id: int,
    name: str,
):
    return id, name


class Goods(BaseModel):
    id: int
    name: int
    price: float


class Goods_search(BaseModel):
    name: str
    price: Optional[float] = (None,)
    InStock: Optional[bool] = (None,)
    IsHalal: Optional[bool] = (None,)


@app.get("/RMU/Goods")
def orders(
    search: Goods_search = Depends(),
):
    new_good = {
        "name": search.name,
        "price": search.price,
        "InStock": search.InStock,
        "IsHalal": search.IsHalal,
    }
    return new_good


class Log_history(BaseModel):
    id: int
    login: int
    login_date: str
    logoff_date: str
    full_time: str


class Goods_search(BaseModel):
    login: Optional[str] = (None,)
    login_date: Optional[str] = (None,)
    logoff_date: Optional[str] = (None,)
    full_time: Optional[int] = (None,)


@app.get("/RMU/Log_history")
def history_of_logs(
    search: Goods_search = Depends(),
):
    new_log = {
        "login": search.login,
        "login_date": search.login_date,
        "logoff_date": search.logoff_date,
        "full_time": search.full_time,
    }
    return new_log


@app.get("/RMU/hotels")
async def get_hotels():
    async with async_session_maker() as session:
        query = select(Hotels)
        hotels = (await session.execute(query)).scalars().all()
        # new_user = {
        #'id': user.id,
        #'name': user.name,
        #'password': user.password,
        # }
        return [
            {
                "id": hotel.id,
                "name": hotel.name,
                "location": hotel.location,
                "services": hotel.services,
                "rooms_quantity": hotel.rooms_quantity,
                "image_id": hotel.image_id,
            }
            for hotel in hotels
        ]
