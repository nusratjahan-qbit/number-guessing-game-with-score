
import random
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Number Guessing Challenge",
    page_icon="🎯",
    layout="centered"
)


# --------------------------------------------------
# GAME SETTINGS
# --------------------------------------------------

DIFFICULTY_LEVELS = {
    "Easy": {"max_number": 10, "max_attempts": 4},
    "Medium": {"max_number": 20, "max_attempts": 5},
    "Hard": {"max_number": 50, "max_attempts": 6}
}


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

def initialize_session():
    """Initialize game variables in Streamlit session state."""

    defaults = {
        "total_score": 0,
        "rounds_played": 0,
        "game_active": False,
        "secret_number": None,
        "difficulty": None,
        "max_number": 10,
        "max_attempts": 4,
        "attempts": 0,
        "round_score": 0,
        "feedback": "",
        "outcome": None
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


initialize_session()


# --------------------------------------------------
# START A NEW ROUND
# --------------------------------------------------

def start_new_round(difficulty):
    """Start a new round without resetting the total score."""

    settings = DIFFICULTY_LEVELS[difficulty]

    st.session_state.difficulty = difficulty
    st.session_state.max_number = settings["max_number"]
    st.session_state.max_attempts = settings["max_attempts"]

    st.session_state.secret_number = random.randint(
        1, st.session_state.max_number
    )

    st.session_state.attempts = 0
    st.session_state.round_score = 0
    st.session_state.feedback = ""
    st.session_state.outcome = None

    st.session_state.rounds_played += 1
    st.session_state.game_active = True


# --------------------------------------------------
# PROCESS THE PLAYER'S GUESS
# --------------------------------------------------

def check_guess(guess):
    """Check the guess and update score and game status."""

    st.session_state.attempts += 1

    secret = st.session_state.secret_number
    attempts = st.session_state.attempts
    max_attempts = st.session_state.max_attempts

    if guess == secret:

        # Higher points for fewer attempts
        points = (max_attempts - attempts + 1) * 10

        st.session_state.round_score = points
        st.session_state.total_score += points

        st.session_state.outcome = "won"
        st.session_state.feedback = ""
        st.session_state.game_active = False

    else:

        if guess < secret:
            st.session_state.feedback = "low"
        else:
            st.session_state.feedback = "high"

        if attempts >= max_attempts:
            st.session_state.outcome = "lost"
            st.session_state.game_active = False


# --------------------------------------------------
# RESET THE SCORE
# --------------------------------------------------

def reset_score():
    """Reset the overall score and round history."""

    st.session_state.total_score = 0
    st.session_state.rounds_played = 0
    st.session_state.game_active = False
    st.session_state.secret_number = None
    st.session_state.difficulty = None
    st.session_state.attempts = 0
    st.session_state.round_score = 0
    st.session_state.feedback = ""
    st.session_state.outcome = None


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("🎯 Number Guessing Challenge")

st.markdown(
    "Test your luck and logic! Guess the secret number "
    "and earn points for every successful round."
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Game Settings")

    selected_difficulty = st.selectbox(
        "Choose Difficulty",
        options=list(DIFFICULTY_LEVELS.keys()),
        disabled=st.session_state.game_active
    )

    st.markdown("---")

    st.subheader("🏆 Scoring Rules")

    st.markdown(
        """
        - First correct guess: Maximum points
        - Fewer attempts: More points
        - Wrong guesses: No points
        - Play again: Keep accumulated points
        """
    )

    if st.button(
        "🔄 Reset Score",
        use_container_width=True,
        disabled=st.session_state.game_active
    ):
        reset_score()
        st.rerun()


# --------------------------------------------------
# SCOREBOARD
# --------------------------------------------------

st.subheader("🏆 Your Scoreboard")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Score",
    f"{st.session_state.total_score} pts"
)

col2.metric(
    "Rounds Played",
    st.session_state.rounds_played
)

col3.metric(
    "Current Round",
    st.session_state.rounds_played
)

st.divider()


# --------------------------------------------------
# GAME INFORMATION
# --------------------------------------------------

if st.session_state.game_active:

    st.subheader(
        f"🎮 Round {st.session_state.rounds_played}"
    )

    st.info(
        f"Difficulty: {st.session_state.difficulty} | "
        f"Guess between 1 and {st.session_state.max_number}"
    )

    st.write(
        f"Maximum Attempts: {st.session_state.max_attempts}"
    )

    st.write(
        f"Attempts Used: {st.session_state.attempts} / "
        f"{st.session_state.max_attempts}"
    )

    progress = (
        st.session_state.attempts /
        st.session_state.max_attempts
    )

    st.progress(progress)

    # Show hints
    if st.session_state.feedback == "low":
        st.warning("📉 Too Low! Try a higher number.")

    elif st.session_state.feedback == "high":
        st.warning("📈 Too High! Try a lower number.")

    # Guess input
    with st.form("guess_form"):

        guess = st.number_input(
            "Enter your guess:",
            min_value=1,
            max_value=st.session_state.max_number,
            value=1,
            step=1
        )

        submitted = st.form_submit_button(
            "🎯 Submit Guess",
            use_container_width=True
        )

    if submitted:
        check_guess(guess)
        st.rerun()


# --------------------------------------------------
# ROUND RESULT
# --------------------------------------------------

if st.session_state.outcome == "won":

    st.balloons()

    st.success("🎉 Congratulations! You guessed correctly!")

    st.markdown(
        f"""
        ### 🏆 Round Completed!

        - Correct Number: **{st.session_state.secret_number}**
        - Attempts Used: **{st.session_state.attempts}**
        - Points Earned: **{st.session_state.round_score}**
        """
    )

elif st.session_state.outcome == "lost":

    st.error("😢 Game Over! Better luck next time.")

    st.markdown(
        f"""
        - Correct Number: **{st.session_state.secret_number}**
        - Attempts Used: **{st.session_state.attempts}**
        - Points Earned: **0**
        """
    )


# --------------------------------------------------
# START GAME / PLAY AGAIN
# --------------------------------------------------

if not st.session_state.game_active:

    if st.session_state.rounds_played == 0:
        button_label = "🚀 Start Game"
    else:
        button_label = "▶️ Play Again"

    if st.button(
        button_label,
        use_container_width=True,
        type="primary"
    ):
        start_new_round(selected_difficulty)
        st.rerun()


# --------------------------------------------------
# FINAL SUMMARY
# --------------------------------------------------

if st.session_state.rounds_played > 0 and not st.session_state.game_active:

    st.divider()

    st.subheader("📊 Game Summary")

    st.metric(
        "Your Cumulative Score",
        f"{st.session_state.total_score} points"
    )

    st.caption(
        "Your score is maintained when you play additional rounds "
        "during this app session."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "🎯 Number Guessing Challenge | Built with Python and Streamlit"
)
