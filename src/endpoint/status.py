from fastapi import APIRouter, Request

from src.schemas import StatusResponse

router = APIRouter(tags=["status"])


@router.get("/status", response_model=StatusResponse, summary="Health check")
def healthcheck(request: Request) -> StatusResponse:
    request.app.state.logger.debug("Health check called")
    return StatusResponse(status="ok")
