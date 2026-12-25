
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.match import Match
from app.core.dependencies import get_current_admin


router = APIRouter(prefix="/api/matches", tags=["Matches"])


class MatchStatusUpdate(BaseModel):
    status: str


@router.get("")
def get_matches(db: Session = Depends(get_db)):
    matches = db.query(Match).order_by(
        Match.created_at.desc()
    ).all()

    return [
        {
            "id": match.id,
            "team1": match.team1,
            "team2": match.team2,
            "status": match.status,
            "current_innings": match.current_innings,
            "total_runs": match.total_runs,
            "wickets": match.wickets,
            "legal_balls": match.legal_balls
        }
        for match in matches
    ]


@router.post("")
def create_match(
    match_id: str,
    team1: str,
    team2: str,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    existing = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Match already exists"
        )

    match = Match(
        id=match_id,
        team1=team1,
        team2=team2,
        status="live"
    )

    db.add(match)
    db.commit()
    db.refresh(match)

    return {
        "message": "Match created successfully",
        "match_id": match.id
    }


@router.patch("/{match_id}/status")
def update_match_status(
    match_id: str,
    request: MatchStatusUpdate,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    allowed_statuses = ["live", "paused", "finished"]

    if request.status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Status must be live, paused, or finished"
        )

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if match is None:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    if match.status == "finished":
        raise HTTPException(
            status_code=400,
            detail="A finished match cannot be restarted"
        )

    match.status = request.status
    db.commit()
    db.refresh(match)

    return {
        "message": f"Match status updated to {match.status}",
        "match_id": match.id,
        "status": match.status
    }
