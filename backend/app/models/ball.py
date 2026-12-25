from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
    Text,
    UniqueConstraint,
    func
)

from app.database.connection import Base


class Ball(Base):
    __tablename__ = "balls"

    id = Column(Integer, primary_key=True, index=True)

    match_id = Column(
        String(50),
        ForeignKey("matches.id"),
        nullable=False,
        index=True
    )

    seq = Column(Integer, nullable=False)

    innings = Column(Integer, nullable=False)
    over_number = Column(Integer, nullable=False)
    ball_in_over = Column(Integer, nullable=False)

    batter_runs = Column(Integer, default=0)
    extra_runs = Column(Integer, default=0)
    total_runs = Column(Integer, default=0)

    extra_type = Column(String(20), nullable=True)

    wicket = Column(Boolean, default=False)
    legal_delivery = Column(Boolean, default=True)

    commentary = Column(Text, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    __table_args__ = (
        UniqueConstraint(
            "match_id",
            "seq",
            name="uq_match_ball_sequence"
        ),
    )