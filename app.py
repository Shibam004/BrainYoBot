import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

#load environment variables
load_dotenv()

#Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

#load model
model = genai.GenerativeModel("gemini-2.5-flash")

#Streamlit UI
st.title("BrainYoBot 🤖")
st.write("This is a Chatbot using for BRAINWARE UNIVERSITY")


#user input
user_input = st.text_input("Hello, I am BrainUBot, the AI Assistant for BRAINWARE UNIVERSITY: ")

#Button to generate response
if st.button("Generate Response"):
    if user_input.strip() == "":
        st.warning("Please enter a message")
    else:
        prompt = f"""
        You are BrainYoBot.
        Your task is to generate all the queries only for BRAINWARE UNIVERSITY.
        You will not answer any question except BRAINWARE UNIVERSITY queries.
        If the user asks what is the route of BRAINWARE UNIVERSITY from some specific location, then you have to give the route as per there requirements from Google Maps. 
        Answer the user's question clearly.

        User: {user_input}
        AI:
        """
        response = model.generate_content(prompt)
        st.success(response.text)