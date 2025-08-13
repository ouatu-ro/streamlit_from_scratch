import contextvars
import uvicorn
from starlette.applications import Starlette
from starlette.endpoints import WebSocketEndpoint
from starlette.routing import WebSocketRoute

# Create a context variable for storing a value specific to each WebSocket connection
connection_id = contextvars.ContextVar("connection_id")

class WebSocketConnection(WebSocketEndpoint):
    encoding = "text"
    
    async def on_connect(self, websocket):
        await websocket.accept()
        
        # Assign a unique identifier to this connection
        conn_id = id(websocket)
        connection_id.set(conn_id)
        
        await websocket.send_text(f"Connected! Your connection id is {conn_id}.")
    
    async def on_receive(self, websocket, data):
        conn_id = connection_id.get()
        await websocket.send_text(f"Message received: {data} | Connection ID: {conn_id}")
    
    async def on_disconnect(self, websocket, close_code):
        print(f"Connection {connection_id.get()} closed with code {close_code}")

app = Starlette(debug=True, routes=[
    WebSocketRoute("/ws", WebSocketConnection),
])

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
