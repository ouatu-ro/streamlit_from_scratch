import React, { useState } from "react";

function Slider({ id, label, minValue, maxValue, initialValue, onChange }) {
  const [currentValue, setCurrentValue] = useState(initialValue);

  const handleSliderChange = (event) => {
    const value = parseInt(event.target.value, 10);
    setCurrentValue(value);
    onChange(value, id); // Call the onChange callback with the new value
  };

  return (
    <div className="slider-container">
      <input
        type="range"
        min={minValue}
        max={maxValue}
        value={currentValue}
        onChange={handleSliderChange}
        className="slider"
      />
      <span>
        {label}: {currentValue}
      </span>
    </div>
  );
}

export default Slider;
