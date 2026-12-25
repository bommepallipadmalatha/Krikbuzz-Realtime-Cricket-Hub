
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.models.match import Match
from app.models.ball import Ball
from app.websockets.manager import manager


router = APIRouter(tags=["Live WebSocket"])


@router.websocket("/ws")
async def match_websocket(
    websocket: WebSocket,
    matchId: str,
    since: int = Query(default=0, ge=0)
):
    """Replay missed balls, then deliver new balls in real time."""

    db: Session = SessionLocal()
    connected = False

    try:
        match = db.query(Match).filter(
            Match.id == matchId
        ).first()

        if match is None:
            await websocket.close(code=1008)
            return

        await websocket.accept()

        # Keep replay and registration atomic with live broadcasts.
        lock = manager.get_lock(matchId)

        async with lock:
            missed_balls = db.query(Ball).filter(
                Ball.match_id == matchId,
                Ball.seq > since
            ).order_by(
                Ball.seq.asc()
            ).all()

            for ball in missed_balls:
                await websocket.send_json({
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
                })

            manager.active_connections.setdefault(
                matchId, set()
            )
            manager.active_connections[matchId].add(websocket)
            connected = True

        # Wait for client messages and detect disconnections.
        while True:
            await websocket.receive_text()

    except WebSocketDisconnect:
        pass

    finally:
        db.close()

        if connected:
            await manager.disconnect(
                websocket,
                matchId
            )
