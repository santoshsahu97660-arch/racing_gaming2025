import streamlit as st
import random
from datetime import datetime

# ----- Page Setup -----
st.set_page_config(page_title="Mini Racing Game", page_icon="🏎️", layout="centered")
st.title("🏎️ Mini Racing — Streamlit Edition")
st.write("Race against 2 AI opponents. Use Accelerate / Brake / Nitrous and reach the finish line first!")

# ----- Game Constants -----
TRACK_LEN = 30  # number of positions to finish
CAR = "🚗"
AI1 = "🚙"
AI2 = "🏎️"
FINISH_FLAG = "🏁"
EMPTY = "·"

# ----- Initialize session state -----
if "players" not in st.session_state:
    # each player dict: name, pos, speed, nitro_used
    st.session_state.players = [
        {"name": "You", "emoji": CAR, "pos": 0, "speed": 1, "nitro_used": False},
        {"name": "AI 1", "emoji": AI1, "pos": 0, "speed": 1, "nitro_used": True},
        {"name": "AI 2", "emoji": AI2, "pos": 0, "speed": 1, "nitro_used": True},
    ]
if "turn" not in st.session_state:
    st.session_state.turn = 0
if "leaderboard" not in st.session_state:
    st.session_state.leaderboard = []  # list of (name, time)
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "message" not in st.session_state:
    st.session_state.message = ""

# ----- Controls -----
col1, col2, col3, col4 = st.columns([1,1,1,1])
with col1:
    if st.button("🔼 Accelerate"):
        # increase speed by 1 (max 5)
        p = st.session_state.players[0]
        p["speed"] = min(5, p["speed"] + 1)
        st.session_state.message = f"Speed up! Current speed: {p['speed']}"
with col2:
    if st.button("🔽 Brake"):
        p = st.session_state.players[0]
        p["speed"] = max(0, p["speed"] - 1)
        st.session_state.message = f"Braked. Current speed: {p['speed']}"
with col3:
    if st.button("⚡ Nitrous (one-time)"):
        p = st.session_state.players[0]
        if not p["nitro_used"]:
            p["pos"] += 4
            p["nitro_used"] = True
            st.session_state.message = "⚡ Nitrous used! Big jump!"
        else:
            st.session_state.message = "⚠️ Nitrous already used!"
with col4:
    if st.button("🔁 Restart"):
        st.session_state.players = [
            {"name": "You", "emoji": CAR, "pos": 0, "speed": 1, "nitro_used": False},
            {"name": "AI 1", "emoji": AI1, "pos": 0, "speed": 1, "nitro_used": True},
            {"name": "AI 2", "emoji": AI2, "pos": 0, "speed": 1, "nitro_used": True},
        ]
        st.session_state.turn = 0
        st.session_state.start_time = None
        st.session_state.message = "Game reset. Ready to race!"

st.write("")  # small spacer

# Start timer on first action
if st.session_state.start_time is None:
    st.session_state.start_time = datetime.now()

# ----- Advance Turn (Drive) -----
if st.button("▶️ Next Turn (Drive)"):
    st.session_state.turn += 1
    # Player moves by their speed +/- small randomness and chance events
    player = st.session_state.players[0]
    drift = random.choice([-1, 0, 0, 1])  # small random
    event_roll = random.random()
    # random oil slip (small chance)
    if event_roll < 0.06:
        slip = -2
        player["pos"] += max(0, player["speed"] + drift + slip)
        st.session_state.message = "😵 Oil spill! You slipped a bit!"
    # small boost (rare)
    elif event_roll > 0.94:
        boost = 3
        player["pos"] += max(0, player["speed"] + drift + boost)
        st.session_state.message = "🔥 Lucky boost! Speed surge!"
    else:
        player["p]()
