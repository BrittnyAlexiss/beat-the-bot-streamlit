import streamlit as st

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #1f005c, #5b0060, #870160, #ac255e, #ca485c);
    color: white;
}

[data-testid="stHeader"] {
    background: transparent;
}

h1, h2, h3 {
    text-align: center;
}

div.stButton > button {
    font-size: 20px;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)


# initializing the state of the values
if "low" not in st.session_state:
    st.session_state.low = 1
if "high" not in st.session_state:
    st.session_state.high = 100
if "guess_count" not in st.session_state:
    st.session_state.guess_count = 1
if "game_over" not in st.session_state:
    st.session_state.game_over = False

#initialize guess
if "guess" not in st.session_state:
    st.session_state.guess = (st.session_state.low + st.session_state.high )//2

st.title("Beat the Bot 🤖")
st.subheader("🏁 Algorithm Challenge: Can you beat the bot?")
st.caption("Think of a number from 1–100. Don’t say it — just click ⬆️ Higher, ⬇️ Lower, or ✅ Correct.")
col1, col2, col3 = st.columns(3)

with col1:
    higher = st.button("⬆️ Higher", use_container_width=True, disabled=st.session_state.game_over)
with col2:
    lower = st.button("⬇️ Lower", use_container_width=True, disabled=st.session_state.game_over)
with col3:
    correct = st.button("✅ Correct", use_container_width=True, disabled=st.session_state.game_over)

if higher and not st.session_state.game_over:
    st.session_state.low = st.session_state.guess + 1
    st.session_state.guess_count += 1
    st.session_state.guess = (st.session_state.low + st.session_state.high )//2

if lower and not st.session_state.game_over:
    st.session_state.high = st.session_state.guess - 1
    st.session_state.guess_count += 1
    st.session_state.guess = (st.session_state.low + st.session_state.high )//2

st.markdown("### 📊 Scoreboard")
st.write(f"**Guesses:** {st.session_state.guess_count}")
st.write(f"**Range:** {st.session_state.low} to {st.session_state.high}")

st.markdown(f"""
<div style='text-align: center; font-size: 80px; font-weight: bold;'>
🤖 {st.session_state.guess}
</div>
""", unsafe_allow_html=True)

if correct and not st.session_state.game_over:
    st.markdown("## 🤖💡 I READ YOUR MIND!")
    st.session_state.game_over = True
    st.success(f"🎉 GOT IT! I guessed your number in {st.session_state.guess_count} tries!")
    st.balloons()

if st.session_state.game_over:   
    if st.button("Play Again?"):
        st.session_state.low = 1
        st.session_state.high = 100
        st.session_state.guess_count = 1
        st.session_state.game_over = False
        st.session_state.guess = (st.session_state.low + st.session_state.high )//2
        st.rerun()