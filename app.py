import streamlit as st
import random

# 🎮 Page setup
st.set_page_config(page_title="Rock Paper Scissors", page_icon="✊", layout="centered")

st.title("✊ 🖐️ ✌️ Rock Paper Scissors Game")
st.write("Let's see who wins — You or Computer 😎")

# 🎯 Options
choices = ["Rock ✊", "Paper 🖐️", "Scissors ✌️"]

# 📥 User choice
user_choice = st.radio("Choose your move:", choices)

# 🎰 Computer choice
computer_choice = random.choice(choices)

# 🆚 Button to play
if st.button("Play 🎮"):
    st.write(f"🧍 You chose: **{user_choice}**")
    st.write(f"💻 Computer chose: **{computer_choice}**")
    
    # 🏁 Decide Winner
    if user_choice == computer_choice:
        st.info("😐 It's a Tie!")
    elif (
        (user_choice == "Rock ✊" and computer_choice == "Scissors ✌️")
        or (user_choice == "Paper 🖐️" and computer_choice == "Rock ✊")
        or (user_choice == "Scissors ✌️" and computer_choice == "Paper 🖐️")
    ):
        st.success("🎉 You Win!")
        st.balloons()
    else:
        st.error("💻 Computer Wins! Try Again 😅")

st.write("---")
