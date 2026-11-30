import streamlit as st
import pickle
from text_preprocessing import clean_text

@st.cache_resource
def load_model():
    with open("spam_detector.pkl", "rb") as file:
        model = pickle.load(file)

    return model


model = load_model()

st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩",
    layout="centered"
)

st.title("SMS Spam Detector")

st.write(
    "Welcome! This application uses Machine Learning "
    "to determine whether an SMS message is spam or not."
)

st.subheader("Enter Your Message")

user_message = st.text_area(
    "Paste your SMS message below:",
    placeholder="Example: Congratulations! You have won a free prize.",
    height=150
)

if st.button("Check Message"):

    if user_message.strip() == "":
        st.warning("Please enter a message first.")

    else:
        prediction = model.predict([user_message])[0]

        probabilities = model.predict_proba([user_message])[0]

        predicted_index = list(model.classes_).index(prediction)

        confidence = probabilities[predicted_index] * 100

        if prediction == "spam":
            st.error("SPAM MESSAGE DETECTED!")

        else:
            st.success("THIS MESSAGE IS NOT SPAM!")

        st.metric(
            label="Prediction Confidence",
            value=f"{confidence:.2f}%"
        )