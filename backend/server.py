from copy import deepcopy
import sys
import asyncio
import importlib
import threading
import traceback
from typing import Literal
from fastapi import FastAPI, WebSocket
from pydantic import BaseModel, ValidationError
import context
context.set_is_initialized(False)
context.set_state({"trudy": 0, "judy": 0})
MODULE_NAME = "app"


class Acknowledgment(BaseModel):
    type: Literal["acknowledgment"]
    message: str

class ServerMessage(BaseModel):
    type: Literal["server_message"]
    message: str

class ClientMessage(BaseModel):
    type: Literal["client_message"]
    message: str

class ClientObject(BaseModel):
    type: Literal["client_object"]
    object: dict

class ServerState(BaseModel):
    type: Literal["server_state"]
    state: dict

app = FastAPI()

@app.get("/")
def read_root():
    print("Inside root")
    context.context_state.set({})
    print(f"{id(context.context_state)=}")
    print(f"{id(context.context_state.get())=}")
    return {"Hello": "World"}


@app.websocket("/stream")
async def send_and_receive_state(websocket: WebSocket):
    await websocket.accept()
    initial_message = ServerMessage(
        type="server_message",
        message="Connection established! Please acknowledge."
    )

    await websocket.send_json(initial_message.model_dump())
    try:
        acknowledge_data = await websocket.receive_json()
        acknowledgement = Acknowledgment(**acknowledge_data)
        assert acknowledgement.message == "Client: Acknowledged"
        context.set_is_initialized(False)
        context.set_state({})
        context.set_state_updated({})
        if MODULE_NAME in sys.modules:
            importlib.reload(sys.modules[MODULE_NAME])

        else:
            importlib.import_module(MODULE_NAME)

        print("NEW CONNECTION")
        print(f"{context.context_state}")
        context.context_is_initialized.set(True)
        print(f"{context.get_state()=}")

        await websocket.send_json(ServerState(type="server_state", state=context.get_state()).model_dump())

        while True:
            state = context.context_state.get()
            context.set_state_updated({})
            state_updated = context.get_state_updated()
            data = await websocket.receive_json()

            if data["type"] == "slider_change":
                state[data["id"]]["value"] = data["newValue"]
                state_updated[data["id"]] = deepcopy(state[data["id"]])
            if data["type"] == "button_click":
                state[data["id"]]["clicked"] = True
                state_updated[data["id"]] = deepcopy(state[data["id"]])

            print(f"{(context.context_state.get())=}")
            print(f"Inside async_task: Task {asyncio.current_task()} running in thread {threading.current_thread().name}, ID: {threading.get_ident()}")
            print(f"{id(context.context_state)=}")
            print(f"{id(context.context_state.get())=}")
            print(f"{id(context.context_is_initialized)=}")
            print(f"{id(context.context_is_initialized.get())=}")
            print("\n\n")

            context.set_state(state)
            context.set_state_updated(state_updated)
            context.set_is_initialized(True)

            importlib.reload( sys.modules[MODULE_NAME])
            correct_order_updated_dict = {k: context.get_state_updated()[k] for k in context.get_state().keys() if k in context.get_state_updated()}
            await websocket.send_json(ServerState(type="server_state", state=correct_order_updated_dict).model_dump())
            context.get_state()[data["id"]]["clicked"] = False

    
    except ValidationError as e:
        # Handle cases where incoming JSON does not match the expected model
        print("Validation Error:", e)
        error_message = ServerMessage(
            type="server_message",
            message=f"Invalid message format: {str(e)}"
        )
        await websocket.send_json(error_message.json())

    except Exception as e:
        print("Error:", e)
        print(traceback.format_exc())
        await websocket.close()
        return

