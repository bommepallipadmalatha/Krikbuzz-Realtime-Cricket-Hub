
import asyncio
import json
import urllib.request

import websockets


def get_latest_sequence():
    url = "http://127.0.0.1:8000/api/matches/demo/balls?since=0"

    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode())

    balls = data["balls"]

    if not balls:
        return 0

    return max(ball["seq"] for ball in balls)


async def test_live_connection():
    latest_seq = get_latest_sequence()

    print("Latest saved sequence:", latest_seq)
    print("Connecting for NEW live deliveries...")

    url = (
        "ws://127.0.0.1:8000/ws"
        f"?matchId=demo&since={latest_seq}"
    )

    async with websockets.connect(url) as websocket:
        print("WebSocket connected!")
        print("Waiting for three NEW deliveries...\n")

        for _ in range(3):
            message = await asyncio.wait_for(
                websocket.recv(),
                timeout=10
            )

            ball = json.loads(message)

            print(
                f"Sequence: {ball['seq']} | "
                f"Over: {ball['over']}.{ball['ball_in_over']} | "
                f"Runs: {ball['total_runs']} | "
                f"{ball['commentary']}"
            )

    print("\nLive delivery test completed!")


if __name__ == "__main__":
    asyncio.run(test_live_connection())
