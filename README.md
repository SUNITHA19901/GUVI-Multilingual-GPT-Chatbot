 GUVI-Multilingual-GPT-Chatbot

 Project Overview
This project is a Multilingual FAQ Chatbot built with Streamlit that allows users to interact with the chatbot in any language. The chatbot automatically detects the user’s language, translates the input into English, retrieves the most relevant answer from predefined FAQs using fuzzy matching, and finally translates the bot’s response back to the user’s original language.
The chatbot is designed to provide instant answers to frequently asked questions about GUVI, an EdTech platform incubated by IIT-Madras and IIM-A.

🚀 Features

•	🌍 Multilingual Support: Users can type in any language (e.g., English, Hindi, Tamil, Kannada, etc.).
•	🧠 Smart Question Matching: Uses RapidFuzz fuzzy matching to find the closest matching FAQ.
•	🔄 Automatic Translation: Input is translated to English, processed, and response is translated back.
•	🎨 Streamlit UI: Simple, interactive, and user-friendly web interface.
•	💾 Conversation History: Maintains chat history in the session.

🛠️ Tech Stack

•	Python 3.9+
•	Streamlit – for frontend UI
•	langdetect – for automatic language detection
•	googletrans – for real-time translation
•	RapidFuzz – for fuzzy string matching of FAQs
•	Regex (optional) – for text cleaning

⚙️ How It Works

1.	User Input: User enters a query in any language.
2.	Language Detection: The app detects the language using langdetect.
3.	Translation to English: User’s message is translated to English using googletrans.
4.	FAQ Matching: Uses RapidFuzz to compare the translated query with predefined FAQs and selects the best match if similarity score > 60%.
5.	Response Translation: The bot’s English response is translated back into the detected language.
6.	Display: Chat history is shown with user and bot messages.

   Future Improvements
   
•	Integrate with LLMs (GPT, HuggingFace Transformers) for dynamic responses.
•	Add speech-to-text and text-to-speech for voice-enabled chatbot.
•	Store chat logs in a database for analytics.
•	Deploy on Streamlit Cloud / HuggingFace Spaces 


