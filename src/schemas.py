from pydantic import BaseModel


class TipCreate(BaseModel):
    title: str
    content: str


class TipResponse(BaseModel):
    id: int
    title: str
    content: str

    model_config = {"from_attributes": True}


class StatusResponse(BaseModel):
    status: str
