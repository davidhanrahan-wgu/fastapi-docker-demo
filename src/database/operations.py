import logging

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from src.database.models import DockerTip

logger = logging.getLogger(__name__)


def create_tip(db: Session, title: str, content: str) -> DockerTip:
    tip = DockerTip(title=title, content=content)
    db.add(tip)
    db.commit()
    db.refresh(tip)
    logger.info("Persisted tip id=%d", tip.id)
    return tip


def get_random_tip(db: Session) -> DockerTip | None:
    stmt = select(DockerTip).order_by(func.random()).limit(1)
    return db.scalars(stmt).first()
