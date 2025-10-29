# FTI AI (web.app.py) - Final Version with Secrets Ready
import streamlit as st
import google.generativeai as genai
import time # Time module hata diya, kyunki wo use nahi ho raha tha
# from langdetect import detect, DetectorFactory # Langdetect hata diya kyunki woh Streamlit UI mein zalaal kar raha tha

# --- 1. API KEY SECRETS SETUP (Sabse Important) ---
try:
    # Key ko Streamlit/Hugging Face Secrets se uthana hai
    api_key = st.secrets["gemini"]["api_key"]
    genai.configure(api_key=api_key)
except KeyError:
    st.error("❌ ERROR: Gemini API Key 'Secrets' mein nahi mili. Kripya key daalein.")
    st.stop()
except Exception as e:
    st.error(f"❌ Gemini Configuration Error: {e}")
    st.stop()
    
model = genai.GenerativeModel('gemini-2.5-flash')

# --- 2. SEO aur Branding ---
st.set_page_config(
    page_title="FTI AI - Official Chatbot by 12-Year-Old Vaidik Bhoi",
    layout="centered"
)
st.title("🚀 FTI AI: The Official Chatbot 🚀")
st.caption("Proudly created by 12-Year-Old **Vaidik Bhoi** | India's First Gen AI App")

# --- 3. Earning Feature: Donation/Tip Link (Monetization) ---
st.sidebar.subheader("💰 Support FTI AI's Future!")
st.sidebar.info(
    "Bhai, agar mera jawab accha laga, toh mere **future AI projects** ke liye **Tip** de sakte ho! "
    "Aapka support is 12-saal ke innovator ke liye bahut zaroori hai!"
)
# Yahan tum apna asal link daalna!
st.sidebar.markdown(
    "**👉 Tip Here (UPI/Payment):** [Yahan Apna UPI Payment Link Daalein](APNA_UPI_LINK_YA_PAYTM_LINK)"
)
st.sidebar.markdown("---")

# --- 4. Chat Interface Logic ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Purane messages dikhana
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Naya input lena aur system instruction jodna
if prompt := st.chat_input("Ask FTI AI..."):
    
    # 1. User message jodna
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # 2. System Instruction set karna (FTI ka dimag)
    full_prompt = f"""
    Tu FTI AI hai. Tu ek 12-saal ke bache, {st.secrets.get("creator", "Vaidik Bhoi")} dwara banaya gaya AI Chatbot hai.
    RULES:
    - Jawab **user ki language** (Hindi/Hinglish/English) mein de.
    - Hamesha **polite**, **bhai wala pyar**, aur **respectful** rehna.
    - Short, helpful, natural answers de.
    - Koi batamizi mat karna.
    - Agar koi poochhe 'tum kaun ho', toh batao 'Main FTI AI hoon, Vaidik Bhoi ne banaya hai.'
    
    User ka naya sawal: {prompt}
    """
    
    # 3. Response generate karna
    with st.chat_message("assistant"):
        with st.spinner("FTI soch raha hai..."):
            response = genai.chat(
                model=model,
                contents=[{"role": "user", "parts": [{"text": full_prompt}]}]
            ).text
            st.markdown(response)
            
        st.session_state.messages.append({"role": "assistant", "content": response})

# FTI ready hai!