import streamlit as st
import random

st.set_page_config(page_title="💗 Date Request 💗", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Lato:wght@300;400&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: #0d0a12 !important;
}

[data-testid="stAppViewContainer"] {
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 100vh;
}

[data-testid="block-container"] {
    padding-top: 4rem;
}

.card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,150,180,0.2);
    border-radius: 28px;
    padding: 60px 70px;
    text-align: center;
    box-shadow: 0 0 80px rgba(220,80,120,0.15);
    animation: cardIn 0.8s cubic-bezier(0.34,1.56,0.64,1) both;
}

@keyframes cardIn {
    from { opacity: 0; transform: scale(0.7) translateY(30px); }
    to   { opacity: 1; transform: scale(1) translateY(0); }
}

.heart-icon {
    font-size: 3rem;
    display: block;
    margin-bottom: 20px;
    animation: heartbeat 1.4s ease-in-out infinite;
}

@keyframes heartbeat {
    0%,100% { transform: scale(1); }
    14%     { transform: scale(1.2); }
    28%     { transform: scale(1); }
    42%     { transform: scale(1.1); }
    56%     { transform: scale(1); }
}

h1.title {
    font-family: 'Playfair Display', serif !important;
    font-size: 2rem !important;
    color: #ffd6e0 !important;
    margin-bottom: 8px !important;
}

.subtitle {
    font-size: 0.85rem;
    color: rgba(255,210,220,0.45);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 44px;
    font-family: 'Lato', sans-serif;
}

/* YES button */
div[data-testid="column"]:first-child button {
    background: linear-gradient(135deg, #e0396b, #c0284f) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 16px 40px !important;
    font-size: 1.1rem !important;
    font-family: 'Lato', sans-serif !important;
    box-shadow: 0 4px 24px rgba(200,40,80,0.4) !important;
    width: 100% !important;
    transition: transform 0.15s, box-shadow 0.15s !important;
}

div[data-testid="column"]:first-child button:hover {
    transform: scale(1.06) !important;
    box-shadow: 0 8px 32px rgba(200,40,80,0.6) !important;
}

/* NO button — faded, looks disabled */
div[data-testid="column"]:last-child button {
    background: transparent !important;
    color: rgba(255,180,200,0.45) !important;
    border: 1px solid rgba(255,150,170,0.18) !important;
    border-radius: 50px !important;
    font-size: 0.9rem !important;
    font-family: 'Lato', sans-serif !important;
    font-weight: 300 !important;
    width: 100% !important;
    cursor: not-allowed !important;
    pointer-events: none !important;       /* non-clickable */
    opacity: 0.6 !important;
}

.success {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem;
    color: #ffd6e0;
    margin-top: 16px;
    animation: fadeIn 0.6s ease both;
}

.success-sub {
    color: rgba(255,200,210,0.5);
    font-size: 0.85rem;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-top: 6px;
    font-family: 'Lato', sans-serif;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* floating hearts background */
.hearts-bg {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;
}

.fh {
    position: absolute;
    bottom: -50px;
    font-size: 1.3rem;
    animation: floatUp var(--fd) ease-in infinite;
    animation-delay: var(--del);
    opacity: 0;
}

@keyframes floatUp {
    0%   { transform: translateY(0) rotate(0deg);   opacity: 0.7; }
    100% { transform: translateY(-110vh) rotate(360deg); opacity: 0; }
}
</style>

<!-- floating hearts -->
<div class="hearts-bg" id="hbg"></div>
<script>
const hbg = document.getElementById('hbg');
const emojis = ['❤️','💕','💗','💓','🌹','✨'];
for (let i = 0; i < 18; i++) {
    const d = document.createElement('div');
    d.className = 'fh';
    d.textContent = emojis[Math.floor(Math.random()*emojis.length)];
    d.style.cssText = `left:${Math.random()*100}%;--fd:${6+Math.random()*8}s;--del:${Math.random()*10}s`;
    hbg.appendChild(d);
}
</script>
""", unsafe_allow_html=True)

no_messages = [
    "No",
    "Are you sure?",
    "Try again 😅",
    "Wrong button 👀",
    "Still no? 😂",
    "Nice try!",
    "Not a chance 💀",
    "Nope nope nope",
]

if "accepted" not in st.session_state:
    st.session_state.accepted = False
if "no_label" not in st.session_state:
    st.session_state.no_label = "No"

st.markdown("""
<div class="card">
  <span class="heart-icon">💗</span>
  <h1 class="title">Will you go on a date with me?</h1>
  <p class="subtitle">i have a question</p>
</div>
""", unsafe_allow_html=True)

if st.session_state.accepted:
    st.balloons()
    st.markdown("""
    <div style="text-align:center; margin-top:24px;">
      <span style="font-size:4rem; animation: heartbeat 1.4s infinite;">💖</span>
      <p class="success">Yayyyy!! I'm so happy! ❤️</p>
      <p class="success-sub">i knew you'd say yes</p>
    </div>
    """, unsafe_allow_html=True)
else:
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes ❤️", use_container_width=True):
            st.session_state.accepted = True
            st.rerun()
    with col2:
        # Render the no button (pointer-events: none in CSS keeps it non-clickable)
        # We still handle the click defensively just in case
        if st.button(st.session_state.no_label, use_container_width=True):
            st.session_state.no_label = random.choice(
                [m for m in no_messages if m != st.session_state.no_label]
            )
            st.rerun()
