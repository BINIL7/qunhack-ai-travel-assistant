import streamlit as st
from google import genai

# Gemini API Key
client = genai.Client(api_key="AIzaSyC8vGmGZETNbr3ML2SQO4tRr0Oe0jvubFE")

st.title("AI Travel Itinerary Assistant")

destination = st.text_input("Destination")
days = st.number_input("Number of Days", min_value=1, step=1)
budget = st.text_input("Budget")
interests = st.text_input("Interests")

if st.button("Generate Itinerary"):

    prompt = f"""
    Create a travel itinerary for:

    Destination: {destination}
    Days: {days}
    Budget: {budget}
    Interests: {interests}

    Include:
    - Day wise plan
    - Hotel suggestions
    - Food recommendations
    - Budget tips
    - Travel advice
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        st.subheader("Your AI Travel Plan")
        st.write(response.text)

    except Exception as e:
        st.error(f"Error: {e}")