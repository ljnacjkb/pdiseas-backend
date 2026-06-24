from fastapi import APIRouter
from pydantic import BaseModel

from controllers.predict_controller import predict

router = APIRouter()


class Input(BaseModel):
    speed: int
    hold: int
    flight: int


@router.post("/predict")
def run(data: Input):

    return predict(
        data.speed,
        data.hold,
        data.flight
    )