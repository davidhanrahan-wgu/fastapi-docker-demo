from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from src.database import operations
from src.database.utils import get_db
from src.schemas import TipCreate, TipResponse

router = APIRouter(prefix="/tips", tags=["Tips"])


@router.get("/random", response_model=TipResponse, summary="Get a random Docker tip.")
def random_tip(request: Request, db: Session = Depends(get_db)) -> TipResponse:
    tip = operations.get_random_tip(db)
    if tip is None:
        request.app.state.logger.warning("Random tip requested but no tips exist")
        raise HTTPException(status_code=404, detail="No tips found")
    request.app.state.logger.info("Returned random tip id=%d", tip.id)
    return TipResponse.model_validate(tip)


@router.post(
    "", response_model=TipResponse, status_code=201, summary="Create a new Docker tip."
)
def create_tip(
    request: Request, body: TipCreate, db: Session = Depends(get_db)
) -> TipResponse:
    tip = operations.create_tip(db, title=body.title, content=body.content)
    request.app.state.logger.info("Created tip id=%d title=%r", tip.id, tip.title)
    return TipResponse.model_validate(tip)
