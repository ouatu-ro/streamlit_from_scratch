import contextvars
from fastapi import FastAPI, WebSocket
import uvicorn
import context
# Create a context variable to store the connection ID for each WebSocket connection
connection_id = contextvars.ContextVar("connection_id")

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    # Accept the WebSocket connection
    await websocket.accept()
    
    # Set a unique identifier for this connection
    conn_id = id(websocket)
    connection_id.set(conn_id)
    context.context_state.set({})
    
    # Send a welcome message with the connection ID
    await websocket.send_text(f"Connected! Your connection id is {conn_id}.")
    
    try:
        while True:
            # Receive message from the WebSocket
            data = await websocket.receive_text()
            
            # Get the connection-specific context variable
            conn_id = connection_id.get()
            
            # Send back a response including the connection ID
            await websocket.send_text(f"Message received: {data} | Connection ID: {conn_id} | \
                                      State: {context.context_state.get()} | {id(context.context_state.get())}")
    except:
        # Handle disconnection gracefully
        await websocket.close()
        print(f"Connection {connection_id.get()} closed")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
