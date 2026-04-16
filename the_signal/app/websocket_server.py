import asyncio
import websockets
from processing.image_processor import process_image

async def handle_client(websocket):
    print("✅ Client Connected")

    try:
        async for message in websocket:
            if isinstance(message, str):
                print("Text:", message)
            else:
                print(f"📥 Frame received: {len(message)} bytes")

                # async processing (fast)
                asyncio.create_task(process_image(message))

    except Exception as e:
        print("❌ Connection error:", e)

async def start_server():
    server = await websockets.serve(handle_client, "0.0.0.0", 8765)
    print("🚀 WebSocket Server Started at ws://0.0.0.0:8765")
    await server.wait_closed()