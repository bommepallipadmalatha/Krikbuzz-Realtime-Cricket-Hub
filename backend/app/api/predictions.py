
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.match import Match
from app.models.prediction import Prediction
from app.models.user import User
from app.core.dependencies import get_current_user


router = APIRouter(
    prefix="/api/matches",
    tags=["Predictions"]
)


class PredictionRequest(BaseModel):
    innings: int = Field(ge=1)
    over: int = Field(ge=0)
    bucket: str


VALID_BUCKETS = ["0-5", "6-10", "11+"]


@router.post("/{match_id}/predictions")
def submit_prediction(
    match_id: str,
    data: PredictionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Submit one prediction per fan for the next upcoming over."""

    if data.bucket not in VALID_BUCKETS:
        raise HTTPException(
            status_code=422,
            detail="Bucket must be 0-5, 6-10, or 11+"
        )

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if match is None:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    if data.innings != match.current_innings:
        raise HTTPException(
            status_code=400,
            detail="Prediction must be for the current innings"
        )

    current_over = match.legal_balls // 6
    upcoming_over = current_over + 1

    if data.over != upcoming_over:
        raise HTTPException(
            status_code=400,
            detail=f"Predictions are open only for upcoming over {upcoming_over}"
        )

    existing = db.query(Prediction).filter(
        Prediction.user_id == current_user.id,
        Prediction.match_id == match_id,
        Prediction.innings == data.innings,
        Prediction.over_number == data.over
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="You have already predicted for this over"
        )

    prediction = Prediction(
        user_id=current_user.id,
        match_id=match_id,
        innings=data.innings,
        over_number=data.over,
        bucket=data.bucket,
        points=0
    )

    db.add(prediction)

    try:
        db.commit()
        db.refresh(prediction)

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A prediction already exists for this over"
        )

    return {
        "message": "Prediction submitted successfully",
        "prediction": {
            "id": prediction.id,
            "innings": prediction.innings,
            "over": prediction.over_number,
            "bucket": prediction.bucket,
            "points": prediction.points
        }
    }


@router.get("/{match_id}/leaderboard")
def get_leaderboard(
    match_id: str,
    db: Session = Depends(get_db)
):
    """Return ranked fan scores and prediction statistics."""

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if match is None:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    predictions = db.query(
        Prediction,
        User.name
    ).join(
        User,
        User.id == Prediction.user_id
    ).filter(
        Prediction.match_id == match_id
    ).all()

    scores = {}

    for prediction, user_name in predictions:

        if user_name not in scores:
            scores[user_name] = {
                "name": user_name,
                "points": 0,
                "total_predictions": 0,
                "correct_predictions": 0
            }

        scores[user_name]["points"] += prediction.points
        scores[user_name]["total_predictions"] += 1

        if prediction.points == 10:
            scores[user_name]["correct_predictions"] += 1

    leaderboard = list(scores.values())

    leaderboard.sort(
        key=lambda item: (
            -item["points"],
            -item["correct_predictions"],
            item["name"].lower()
        )
    )

    for index, entry in enumerate(leaderboard, start=1):
        entry["rank"] = index

    return {
        "match_id": match_id,
        "leaderboard": leaderboard
    }
