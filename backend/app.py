import random
import streamcool as sc

# Initialize secret number if not in state
state = sc.get_state()
if "secret_number" not in state:
    state["secret_number"] = random.randint(1, 20)
    state["attempts"] = 0
    state["game_over"] = False

sc.write("🎯 Guess the secret number between 1 and 20", key="game_title")

# Slider for the guess
guess = sc.slider(
    label="Your guess",
    min_value=1,
    max_value=20,
    value=10,
    key="guess_slider"
)

# Guess button
if sc.button("Submit Guess", key="guess_button") and not state["game_over"]:
    state["attempts"] += 1
    if guess == state["secret_number"]:
        sc.write(f"✅ Correct! You guessed it in {state['attempts']} tries.", key="result")
        state["game_over"] = True
    elif guess < state["secret_number"]:
        sc.write("⬆️ Too low! Try a higher number.", key="result")
    else:
        sc.write("⬇️ Too high! Try a lower number.", key="result")

# Show attempts
sc.write(f"Attempts: {state['attempts']}", key="attempts_info")

# Reset button
if sc.button("Restart Game", key="restart_button"):
    state["secret_number"] = random.randint(1, 20)
    state["attempts"] = 0
    state["game_over"] = False
    sc.write("🔄 Game reset! Start guessing.", key="reset_info")
