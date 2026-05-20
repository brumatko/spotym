from fastapi import APIRouter
from fastapi import WebSocket
from fastapi import WebSocketDisconnect

rooms = {}

router = APIRouter()


@router.websocket("/ws/room/{room_name}")
async def room_socket(
    websocket: WebSocket,
    room_name: str
):

    await websocket.accept()

    if room_name not in rooms:

        rooms[room_name] = []

    rooms[room_name].append(websocket)

    try:

        while True:

            data = await websocket.receive_text()

            for connection in rooms[room_name]:

                await connection.send_text(data)

    except WebSocketDisconnect:

        rooms[room_name].remove(websocket)