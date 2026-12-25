
import asyncio
import random

from sqlalchemy import func

from app.database.connection import SessionLocal
from app.models.match import Match
from app.models.ball import Ball
from app.models.prediction import Prediction
from app.websockets.manager import manager


VALID_BUCKETS = ["0-5", "6-10", "11+"]


def generate_delivery(legal_balls):
    over_number = legal_balls // 6
    ball_in_over = (legal_balls % 6) + 1

    batter_runs = 0
    extra_runs = 0
    extra_type = None
    wicket = False
    legal_delivery = True

    outcome = random.random()

    if outcome < 0.07:
        extra_runs = 1
        extra_type = "wide"
        legal_delivery = False
    elif outcome < 0.09:
        extra_runs = 1
        extra_type = "no_ball"
        legal_delivery = False
        batter_runs = random.choice([0, 1, 2, 4])
    elif outcome < 0.13:
        wicket = True
    else:
        batter_runs = random.choices(
            [0, 1, 2, 3, 4, 6],
            weights=[30, 35, 12, 2, 15, 6]
        )[0]

    total_runs = batter_runs + extra_runs

    if wicket:
        commentary = "OUT! The batter has been dismissed."
    elif extra_type == "wide":
        commentary = "Wide ball. One extra run to the batting side."
    elif extra_type == "no_ball":
        commentary = f"No-ball! {total_runs} run(s) added to the total."
    elif batter_runs == 0:
        commentary = "Dot ball. No runs scored."
    elif batter_runs == 4:
        commentary = "FOUR! The batter finds the boundary."
    elif batter_runs == 6:
        commentary = "SIX! The ball goes over the boundary."
    else:
        commentary = f"{total_runs} run(s) scored."

    return {
        "over_number": over_number,
        "ball_in_over": ball_in_over,
        "batter_runs": batter_runs,
        "extra_runs": extra_runs,
        "total_runs": total_runs,
        "extra_type": extra_type,
        "wicket": wicket,
        "legal_delivery": legal_delivery,
        "commentary": commentary
    }


def get_run_bucket(total_runs):
    if total_runs <= 5:
        return "0-5"
    elif total_runs <= 10:
        return "6-10"
    return "11+"


def calculate_points(predicted_bucket, actual_bucket):
    if predicted_bucket not in VALID_BUCKETS:
        return 0

    if predicted_bucket == actual_bucket:
        return 10

    predicted_index = VALID_BUCKETS.index(predicted_bucket)
    actual_index = VALID_BUCKETS.index(actual_bucket)

    if abs(predicted_index - actual_index) == 1:
        return 5

    return 0


def score_completed_over(db, match_id, innings, over_number):
    prediction_over_number = over_number + 1

    actual_runs = db.query(
        func.coalesce(func.sum(Ball.total_runs), 0)
    ).filter(
        Ball.match_id == match_id,
        Ball.innings == innings,
        Ball.over_number == over_number
    ).scalar()

    actual_bucket = get_run_bucket(int(actual_runs))

    predictions = db.query(Prediction).filter(
        Prediction.match_id == match_id,
        Prediction.innings == innings,
        Prediction.over_number == prediction_over_number
    ).all()

    for prediction in predictions:
        prediction.points = calculate_points(
            prediction.bucket,
            actual_bucket
        )

    if predictions:
        print(
            f"{match_id}: Over {prediction_over_number} completed. "
            f"Runs: {actual_runs}, "
            f"Bucket: {actual_bucket}, "
            f"Predictions scored: {len(predictions)}"
        )


async def run_demo_simulator():
    """Generate deliveries for every live match."""

    while True:
        db = SessionLocal()

        try:
            live_matches = db.query(Match).filter(
                Match.status == "live"
            ).all()

            for match in live_matches:
                match_id = match.id

                match.is_demo = True

                # Start the next innings after 20 overs or 10 wickets.
                if match.legal_balls >= 120 or match.wickets >= 10:
                    match.current_innings = (
                        2 if match.current_innings == 1 else 1
                    )
                    match.total_runs = 0
                    match.wickets = 0
                    match.legal_balls = 0

                seq = db.query(
                    func.max(Ball.seq)
                ).filter(
                    Ball.match_id == match_id
                ).scalar() or 0

                delivery = generate_delivery(match.legal_balls)

                ball = Ball(
                    match_id=match_id,
                    seq=seq + 1,
                    innings=match.current_innings,
                    over_number=delivery["over_number"],
                    ball_in_over=delivery["ball_in_over"],
                    batter_runs=delivery["batter_runs"],
                    extra_runs=delivery["extra_runs"],
                    total_runs=delivery["total_runs"],
                    extra_type=delivery["extra_type"],
                    wicket=delivery["wicket"],
                    legal_delivery=delivery["legal_delivery"],
                    commentary=delivery["commentary"]
                )

                db.add(ball)

                match.total_runs += delivery["total_runs"]

                if delivery["wicket"]:
                    match.wickets += 1

                if delivery["legal_delivery"]:
                    match.legal_balls += 1

                db.flush()

                if (
                    delivery["legal_delivery"]
                    and match.legal_balls % 6 == 0
                ):
                    score_completed_over(
                        db=db,
                        match_id=match_id,
                        innings=ball.innings,
                        over_number=delivery["over_number"]
                    )

                db.commit()
                db.refresh(ball)

                ball_data = {
                    "type": "ball",
                    "seq": ball.seq,
                    "innings": ball.innings,
                    "over": ball.over_number,
                    "ball_in_over": ball.ball_in_over,
                    "batter_runs": ball.batter_runs,
                    "extra_runs": ball.extra_runs,
                    "total_runs": ball.total_runs,
                    "wicket": ball.wicket,
                    "legal_delivery": ball.legal_delivery,
                    "commentary": ball.commentary
                }

                await manager.broadcast(match_id, ball_data)

                print(
                    f"{match_id} ball #{ball.seq}: "
                    f"{delivery['commentary']}"
                )

        except Exception as error:
            db.rollback()
            print("Demo simulator error:", error)

        finally:
            db.close()

        await asyncio.sleep(2.5)
