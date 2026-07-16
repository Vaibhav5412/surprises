import streamlit as st

# Page Configuration
st.set_page_config(page_title="For My Ishuu Janu ❤️", page_icon="💖", layout="centered")

# Custom Styling (Romantic theme background & fonts)
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to bottom, #ff9a9e 0%, #fecfef 99%, #fecfef 100%);
    }
    .main-title {
        color: #d81b60;
        font-family: 'Georgia', serif;
        text-align: center;
        font-size: 3rem;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .sub-title {
        color: #c2185b;
        font-family: 'Comic Sans MS', cursive;
        text-align: center;
        font-size: 1.5rem;
    }
    .love-card {
        background-color: rgba(255, 255, 255, 0.85);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin: 15px 0px;
        border-left: 5px solid #d81b60;
    }
    </style>
""", unsafe_allow_html=True)

# Main Header
st.markdown('<div class="main-title">❤️ I Love You Ishuu Janu ❤️</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">You are the best thing that ever happened to me! ✨</div>', unsafe_allow_html=True)

st.write("---")

# Surprise Button
st.write("### 👇 Hey Ishuu, tap this button for a little surprise!")
if st.button("Click here, My Love! 🎈"):
    st.balloons()
    st.markdown("""
        <div style="background-color: #fff; padding: 15px; border-radius: 10px; border: 2px dashed #ff4081; text-align: center; margin-top: 10px;">
            <h3 style="color: #d81b60; margin: 0;">Meri zindagi me aane ke liye thank you! You mean the world to me. 😘</h3>
        </div>
    """, unsafe_allow_html=True)

st.write("---")

# Beautiful Love Sentences (Cards)
st.write("### 🌸 Some things I want to tell you:")

st.markdown("""
<div class="love-card">
    <h4 style="color: #d81b60; margin: 0 0 10px 0;">✨ You make me complete</h4>
    <p style="color: #333; margin: 0; font-size: 1.1rem;">
        "Aapki smile dekh kar mera poora din ban jata hai. Jab bhi aap mere saath hoti ho, mujhe lagta hai ki mere paas duniya ki sabse badi khushi hai."
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="love-card">
    <h4 style="color: #d81b60; margin: 0 0 10px 0;">🔐 Our 3-Year Milestone</h4>
    <p style="color: #333; margin: 0; font-size: 1.1rem;">
        "In 3 saalon me humne kitne saare acche aur pyare moments share kiye hain. Har ek din aapke sath rehna mere liye ek sapne jaisa hai. I promise ki mai hamesha aapka sath nibhaunga."
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="love-card">
    <h4 style="color: #d81b60; margin: 0 0 10px 0;">💖 Mera Sab Kuch</h4>
    <p style="color: #333; margin: 0; font-size: 1.1rem;">
        "Aap sirf meri girlfriend nahi ho, aap meri sabse acchi dost, meri guide aur meri sabse badi support system ho. I love you to the moon and back!"
    </p>
</div>
""", unsafe_allow_html=True)

st.write("---")

# Sweet Little Interactive Dropdown
st.write("### 🎁 Ek chota sa promise card:")
promise = st.selectbox(
    "Choose a promise:",
    ["Pick a promise...", "Hamesha khush rakhne ka...", "Har mushkil me sath dene ka...", "Aapko irritate karne ka... 😜"]
)

if promise == "Hamesha khush rakhne ka...":
    st.info("I promise ki mai hamesha koshish karunga ki aapke face par ye pyaari si smile bani rahe! 😊")
elif promise == "Har mushkil me sath dene ka...":
    st.info("Chahe jaisi bhi situation ho, mera hath hamesha aapke hath me rahega. 🤝")
elif promise == "Aapko irritate karne ka... 😜":
    st.info("Aur haan, ye toh mera sabse bada haq hai! Pyaari si baaton se irritate karna kabhi band nahi hoga! 😂❤️")

st.write("---")
st.markdown('<p style="text-align: center; color: #888;">Created with ❤️ by Vaibhav</p>', unsafe_allow_html=True)