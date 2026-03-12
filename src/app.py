import logging

from fastapi import FastAPI

from src.config import get_settings
from src.endpoint.status import router as status_router
from src.endpoint.tips import router as tips_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)-8s %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    settings = get_settings()

    application = FastAPI(
        title=settings.PROJECT_NAME,
        description=settings.DESCRIPTION,
        docs_url=settings.DOCS_URL,
        redoc_url=settings.REDOC_URL,
    )

    application.state.logger = logger

    application.include_router(status_router)
    application.include_router(tips_router)

    logger.info("%s started!", settings.PROJECT_NAME)
    return application


app = create_app()
