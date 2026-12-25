
import asyncio
import json

from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        self.active_connections = {}
        self.match_locks = {}

    def get_lock(self, match_id: str):
        if match_id not in self.match_locks:
            self.match_locks[match_id] = asyncio.Lock()

        return self.match_locks[match_id]

    async def connect(self, websocket: WebSocket, match_id: str):
        await websocket.accept()

        lock = self.get_lock(match_id)

        async with lock:
            self.active_connections.setdefault(match_id, set())
            self.active_connections[match_id].add(websocket)

    async def disconnect(self, websocket: WebSocket, match_id: str):
        lock = self.get_lock(match_id)

        async with lock:
            connections = self.active_connections.get(match_id)

            if connections:
                connections.discard(websocket)

                if not connections:
                    self.active_connections.pop(match_id, None)

    async def broadcast(self, match_id: str, message: dict):
        lock = self.get_lock(match_id)

        async with lock:
            connections = list(
                self.active_connections.get(match_id, set())
            )

            disconnected = []

            for connection in connections:
                try:
                    await connection.send_text(
                        json.dumps(message)
                    )
                except Exception:
                    disconnected.append(connection)

            for connection in disconnected:
                self.active_connections.get(
                    match_id, set()
                ).discard(connection)


manager = ConnectionManager()
