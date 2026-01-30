from aiogram import Router

from . import start
from . import menu


def include_routers():
    main_router = Router()
    main_router.include_router(start.router)
    main_router.include_router(menu.router)

    return main_router