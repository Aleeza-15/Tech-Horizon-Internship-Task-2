import streamlit as st
import random

# ---------------------------
# Step 1: Define mood-based responses
# ---------------------------
responses = {
    "tired": [
        "Take a short 20-minute nap to recharge.",
        "Go for a quick walk to refresh your mind.",
        "Drink some water and stretch your body."
    ],
    "stressed": [
        "Take a deep breath. Inhale… exhale…",
        "Try writing down your thoughts to clear your head.",
        "Listen to calming music for 10 minutes."
    ],
    "happy": [
        "That’s wonderful! Keep spreading positivity.",
        "Celebrate by doing something you love today.",
        "Share your happiness with a friend or family member."
    ],
    "sad": [
        "It’s okay to feel sad. Talk to someone you trust.",
        "Watch a feel-good movie or listen to uplifting music.",
        "Remember: tough times don’t last, but tough people do."
    ],
    "angry": [
        "Try a short workout to release the tension.",
        "Count to 10 slowly before reacting.",
        "Write down what’s making you angry and then tear the paper."
    ]
}

# ---------------------------
# Step 2: Function to get advice
# ---------------------------
def life_coach(mood):
    mood = mood.lower()
    if mood in responses:
        return random.choice(responses[mood])
    else:
        return "I don’t have advice for that mood yet, but stay positive!"

# ---------------------------
# Streamlit UI
# ---------------------------
st.title("🌟 AI Life Coach")
st.write("Tell me how you feel (e.g., tired, stressed, happy, sad, angry).")

mood_input = st.text_input("How are you feeling right now?")

if st.button("Get Advice"):
    if mood_input:
        advice = life_coach(mood_input)
        st.success(f"💡 Suggestion: {advice}")
    else:
        st.warning("Please enter a mood.")
