import React from "react";

function Button({ id, label, onClick }) {
  const handleClick = () => {
    onClick(id); // Call the onClick callback with the button's id
  };

  return (
    <div className="button-container">
      <button onClick={handleClick} className="button">
        {label}
      </button>
    </div>
  );
}

export default Button;
