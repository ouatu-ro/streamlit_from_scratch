from fastapi import FastAPI, WebSocket
import asyncio
from datetime import datetime, timedelta

app = FastAPI()

# Accumulator for messages
data_accumulator = []
debounce_interval = timedelta(seconds=2)  # Example debounce interval
last_process_time = None

async def heavy_processing_task(data_batch):
    """Simulate a heavy processing task on accumulated data."""
    print(f"Processing batch: {data_batch}")
    await asyncio.sleep(5)  # Simulate long-running task
    print("Processing completed")

async def process_with_debounce():
    """Process accumulated data with debounce logic."""
    global last_process_time, data_accumulator

    while True:
        now = datetime.now()
        if data_accumulator and (last_process_time is None or (now - last_process_time) > debounce_interval):
            last_process_time = now
            data_batch = data_accumulator.copy()
            data_accumulator.clear()
            await heavy_processing_task(data_batch)
        await asyncio.sleep(0.1)  # Check periodically for new data

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    # Start debounce processing in the background
    asyncio.create_task(process_with_debounce())

    while True:
        data = await websocket.receive_text()
        print(f"Received: {data}")
        
        # Accumulate data for processing
        data_accumulator.append(data)
        await websocket.send_text("Message received and accumulated")
