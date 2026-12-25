from sqlalchemy import Column, Integer, String, DateTime, Boolean, func
from app.database.connection import Base


class Match(Base):
    __tablename__ = "matches"

    id = Column(String(50), primary_key=True, index=True)

    team1 = Column(String(100), nullable=False)
    team2 = Column(String(100), nullable=False)

    status = Column(String(30), default="live", nullable=False)

    current_innings = Column(Integer, default=1)
    total_runs = Column(Integer, default=0)
    wickets = Column(Integer, default=0)
    legal_balls = Column(Integer, default=0)

    is_demo = Column(Boolean, default=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
