import React, { useState, useEffect, useRef } from "react";
import Slider from "./components/Slider";
import Button from "./components/Button";
import Text from "./components/Text";

function App() {
  const [acknowledged, setAcknowledged] = useState(false);
  const [serverState, setServerState] = useState(null);
  const socketRef = useRef(null);
  const retryTimeoutRef = useRef(null);
  const isMounted = useRef(false); // Track whether the component is mounted
  const componentMap = {
    slider: (props) => (
      <Slider
        key={props.id}
        id={props.id}
        label={props.label}
        minValue={props.min_value}
        maxValue={props.max_value}
        initialValue={props.value}
        onChange={(newValue) => handleSliderChange(newValue, props.id)}
      />
    ),
    button: (props) => (
      <Button
        key={props.id}
        id={props.id}
        label={props.label}
        onClick={() => handleButtonClick(props.id)}
      />
    ),
    text: (props) => <Text key={props.id} id={props.id} text={props.text} />,
  };

  const handleSliderChange = (value, id) => {
    console.log("Slider Value:", value);

    if (
      socketRef.current &&
      socketRef.current.readyState === WebSocket.OPEN &&
      acknowledged
    ) {
      const changeMessage = {
        type: "slider_change",
        id: id,
        newValue: value,
      };
      socketRef.current.send(JSON.stringify(changeMessage));
      console.log("Change message sent to server:", changeMessage);
    }
  };
  const handleButtonClick = (id) => {
    console.log("Button Clicked:", id);

    if (
      socketRef.current &&
      socketRef.current.readyState === WebSocket.OPEN &&
      acknowledged
    ) {
      const changeMessage = {
        type: "button_click",
        id: id,
        newValue: true,
      };
      socketRef.current.send(JSON.stringify(changeMessage));
      console.log("Change message sent to server:", changeMessage);
    }
  };

  const connectWebSocket = () => {
    socketRef.current = new WebSocket("ws://localhost:8000/stream");

    socketRef.current.onopen = () => {
      console.log("WebSocket is open now.");

      if (socketRef.current.readyState === WebSocket.OPEN) {
        const acknowledgment = {
          type: "acknowledgment",
          message: "Client: Acknowledged",
        };
        socketRef.current.send(JSON.stringify(acknowledgment));
        setAcknowledged(true);
        console.log("Acknowledgment sent to server.");
      }
    };

    socketRef.current.onmessage = (event) => {
      const data = JSON.parse(event.data);
      console.log("Received from server:", data);

      if (data.type === "server_state") {
        setServerState(data.state);
      }
    };

    socketRef.current.onclose = () => {
      console.log("WebSocket is closed now.");
      setAcknowledged(false);

      if (isMounted.current) {
        retryTimeoutRef.current = setTimeout(() => {
          console.log("Attempting to reconnect...");
          connectWebSocket();
        }, 3000); // Reconnect after 3 seconds
      }
    };

    socketRef.current.onerror = (error) => {
      console.log("WebSocket error:", error);
    };
  };

  useEffect(() => {
    if (isMounted.current !== true) {
      // Connect the WebSocket
      connectWebSocket();
    }
    // Set the component as mounted
    isMounted.current = true;
    // Cleanup function
    return () => {
      isMounted.current = false; // Set to false to prevent reconnection attempts
      if (socketRef.current) {
        socketRef.current.close();
      }
      if (retryTimeoutRef.current) {
        clearTimeout(retryTimeoutRef.current);
      }
    };
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>Dynamic Components</h1>

        <div>
          {acknowledged ? (
            <p>Connection acknowledged by server.</p>
          ) : (
            <p>Waiting for server acknowledgment...</p>
          )}
        </div>

        <div>
          <h2>Components from Server State:</h2>
          {Object.entries(serverState || {}).map(([key, config]) => {
            const Component = componentMap[config.type];
            return Component ? (
              <Component key={key} {...config} id={key} />
            ) : null;
          })}
        </div>
      </header>
    </div>
  );
}

export default App;
