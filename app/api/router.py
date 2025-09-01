from fastapi import APIRouter
from app.api.v1 import users, disenrollment

router = APIRouter()


router.include_router(router=users.router, prefix="/v1")
router.include_router(router=disenrollment.router, prefix="/v1")
