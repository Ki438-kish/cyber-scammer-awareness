import streamlit as st
from detector import detect_scam
from safety_tips import tips

st.set_page_config(
    page_title="Cyber Safety Awareness",
    page_icon="🛡️",
    layout="wide"
)

# Website design
st.markdown("""
<style>
.stApp {
    background-color: #f1f5f9;
}
h1, h2, h3 {
    color: #12345a;
}
.hero {
    background: linear-gradient(120deg, #102a43, #176b87);
    color: white;
    padding: 35px;
    border-radius: 15px;
    text-align: center;
}
.hero h1 {
    color: white;
}
.info-card {
    background: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #dbe5ef;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🛡️ Cyber Safety")
menu = st.sidebar.selectbox(
    "Select Page",
    ["Home", "Scam Detection", "Safety Tips", "About Project"]
)

if menu == "Home":
    st.markdown("""
    <div class="hero">
        <h1>Cyber Scammers and Safety Awareness</h1>
        <p>Stay alert. Stay safe. Protect your digital life.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Welcome!")
    st.write(
        "Learn how to identify suspicious messages "
        "and protect yourself from online fraud."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="info-card">🔍 <b>Scam Detection</b>'
            '<p>Check suspicious messages.</p></div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="info-card">🔐 <b>Online Safety</b>'
            '<p>Learn safe internet habits.</p></div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div class="info-card">📚 <b>Awareness</b>'
            '<p>Understand common online scams.</p></div>',
            unsafe_allow_html=True
        )

elif menu == "Scam Detection":
    st.title("🔍 Scam Message Detection")
    st.write("Enter a message to check for suspicious indicators.")

    message = st.text_area("Enter your message")

    if st.button("Check Message"):
        if message.strip():
            result, words = detect_scam(message)

            st.subheader(result)

            if words:
                st.warning("Suspicious indicators: " + str(words))
            else:
                st.info("No suspicious keywords detected.")

            st.caption(
                "This is a basic screening tool. "
                "It cannot guarantee that a message is safe or fraudulent."
            )
        else:
            st.warning("Please enter a message.")

elif menu == "Safety Tips":
    st.title("🔐 Cyber Safety Tips")
    st.write("Follow these tips to stay safe online.")

    for i, tip in enumerate(tips, start=1):
        st.success(f"{i}. {tip}")

elif menu == "About Project":
    st.title("📘 About Our Project")

    st.write("""
    **Project Name:** Cyber Scammers and Safety Awareness Application

    **Objective:**
    To create awareness about online scams and help users
    identify suspicious messages.

    **Technologies Used:**
    - Python
    - Streamlit
    - Pandas
    - Machine Learning (planned for future development)

    **Main Modules:**
    1. Home
    2. Scam Detection
    3. Safety Tips
    4. About Project
    """)