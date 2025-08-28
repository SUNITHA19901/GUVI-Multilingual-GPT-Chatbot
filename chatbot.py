import streamlit as st
from langdetect import detect, DetectorFactory
from googletrans import Translator as GoogleTranslator
from rapidfuzz import fuzz, process   


DetectorFactory.seed = 0


FAQ_DATA = {
    "what is guvi": "GUVI is an IIT-Madras and IIM-A incubated EdTech company that offers coding courses in multiple languages.",
    "what courses are available": "GUVI offers courses in Python, Java, Data Science, Machine Learning, Web Development, AI, and more.",
    "do you provide certificates": "Yes, GUVI provides industry-recognized certificates after successful course completion.",
    "what is zen class": "Zen Class is GUVI's flagship placement-oriented training program with live classes and mentorship.",
    "is guvi free": "GUVI has both free and paid courses. You can explore free coding exercises and paid structured courses."
}


translator = GoogleTranslator()

# Function to find the best matching answer
def get_bot_response(user_input: str) -> str:
    user_input_lower = user_input.lower()

    best_match, score, _ = process.extractOne(
        user_input_lower,
        FAQ_DATA.keys(),
        scorer=fuzz.token_sort_ratio
    )

    if score > 60:  # ✅ Threshold (60% similarity)
        return FAQ_DATA[best_match]
    else:
        return "I'm sorry, I don't have information about that. Please check the GUVI website for more details."


st.set_page_config(page_title="GUVI Multilingual Chatbot", page_icon="🌐", layout="centered")

st.title("🌐 GUVI Multilingual Chatbot")
st.markdown("Talk with the bot in **any language!** Messages will be translated automatically.")

if "conversation" not in st.session_state:
    st.session_state.conversation = []


user_input = st.text_input("💬 Enter your message:")

if st.button("Send") and user_input:
    try:
        
        detected_lang = detect(user_input)

  
        translated_text = translator.translate(user_input, src=detected_lang, dest="en").text

       
        bot_response_en = get_bot_response(translated_text)

     
        final_response = translator.translate(bot_response_en, src="en", dest=detected_lang).text

      
        st.session_state.conversation.append(("You", user_input))
        st.session_state.conversation.append(("Bot", final_response))

    except Exception as e:
        st.error(f"⚠️ Error: {e}")


st.markdown("### 📝 Conversation")
for sender, message in st.session_state.conversation:
    if sender == "You":
        st.markdown(f"**🧑 {sender}:** {message}")
    else:
        st.markdown(f"**🤖 {sender}:** {message}")
