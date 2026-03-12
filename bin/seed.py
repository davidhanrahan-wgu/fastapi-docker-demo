import csv
import sys
from pathlib import Path

from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker

from src.config import get_settings
from src.database.models import Base, DockerTip

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "tips.csv"


def seed() -> None:
    engine = create_engine(get_settings().database_url)
    Base.metadata.create_all(bind=engine)
    session = sessionmaker(bind=engine)()

    try:
        existing = session.scalar(select(DockerTip.id).limit(1))
        if existing is not None:
            count = session.query(DockerTip).count()
            print(f"Database already seeded ({count} tips). Skipping.")
            return

        with CSV_PATH.open() as f:
            reader = csv.DictReader(f)
            tips = [
                DockerTip(title=row["title"], content=row["content"]) for row in reader
            ]

        session.add_all(tips)
        session.commit()
        print(f"Seeded {len(tips)} Docker tips.")
    finally:
        session.close()


if __name__ == "__main__":
    seed()
    sys.exit(0)
