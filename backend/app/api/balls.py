
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.match import Match
from app.models.ball import Ball


router = APIRouter(prefix="/api/matches", tags=["Ball-by-Ball"])


@router.get("/{match_id}/balls")
def get_match_balls(
    match_id: str,
    since: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    """Return match deliveries after the supplied sequence number."""

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if match is None:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    balls = db.query(Ball).filter(
        Ball.match_id == match_id,
        Ball.seq > since
    ).order_by(
        Ball.seq.asc()
    ).all()

    return {
        "match_id": match_id,
        "balls": [
            {
                "seq": ball.seq,
                "innings": ball.innings,
                "over": ball.over_number,
                "ball_in_over": ball.ball_in_over,
                "batter_runs": ball.batter_runs,
                "extra_runs": ball.extra_runs,
                "total_runs": ball.total_runs,
                "extra_type": ball.extra_type,
                "wicket": ball.wicket,
                "legal_delivery": ball.legal_delivery,
                "commentary": ball.commentary
            }
            for ball in balls
        ]
    }
