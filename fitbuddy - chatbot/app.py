import streamlit as st
st.set_page_config(
    page_title="FitBuddy",
    page_icon="💪",
    layout="centered"
)

st.title("💪 FitBuddy")
st.subheader("Your Personal Fitness Assistant")
st.write(
    "Ask questions about fitness, nutrition, hydration, workouts, sleep, and healthy habits."
)

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

user_input = st.text_input("Ask me a fitness question:")

if user_input:
    user_input = user_input.lower()
    if "my name is" in user_input:

        name = user_input.replace("my name is", "").strip()

        st.session_state.user_name = name.title()

        st.success(
            f"Nice to meet you, {st.session_state.user_name}! I'll remember your name during this session."
        )

    elif "hello" in user_input or "hi" in user_input or "hey" in user_input:

        if st.session_state.user_name:
            st.success(
                f"Hello again, {st.session_state.user_name}! How can I help with your fitness goals today?"
            )
        else:
            st.success(
                "Hello! I'm FitBuddy, your personal fitness assistant."
            )

    elif "protein" in user_input:
        st.success("Protein helps build and repair muscles. Good sources include eggs, chicken, fish, paneer, tofu, milk, yogurt, lentils, chickpeas, and nuts.")

    elif "water" in user_input or "hydration" in user_input:
        st.success("Proper hydration is essential for overall health. Most adults should drink around 2-3 liters of water daily, though requirements vary based on activity level and climate.")

    elif (
    "weight loss" in user_input
    or "lose weight" in user_input
    or "fat loss" in user_input
):
        st.success("For weight loss, focus on maintaining a calorie deficit, eating nutritious foods, staying active, and getting enough sleep. Consistency is more important than quick fixes.")

    elif "weight gain" in user_input:
        st.success("For healthy weight gain, consume more calories than you burn, prioritize protein-rich foods, perform strength training, and ensure adequate recovery.")

    elif "exercise" in user_input or "workout" in user_input:
        st.success("Regular exercise improves fitness and overall health. A balanced routine includes strength training, cardio, flexibility exercises, and proper recovery.")

    elif "cardio" in user_input:
        st.success("Cardio exercises such as running, cycling, swimming, and brisk walking improve heart health, endurance, and calorie expenditure.")

    elif "muscle" in user_input:
        st.success("Muscle growth requires progressive overload, sufficient protein intake, proper sleep, and a well-structured strength training program.")

    elif "diet" in user_input:
        st.success("A healthy diet should include lean proteins, whole grains, fruits, vegetables, healthy fats, and adequate hydration.")

    elif "sleep" in user_input:
        st.success("Adults should aim for 7-9 hours of quality sleep per night. Sleep is crucial for recovery, muscle growth, and overall well-being.")

    elif "bmi" in user_input:
        st.success("BMI (Body Mass Index) is a simple measure based on height and weight that can help estimate whether a person's weight falls within a healthy range.")

    elif "stress" in user_input:
        st.success("Managing stress is important for both mental and physical health. Regular exercise, sleep, meditation, and relaxation techniques can help reduce stress.")

    elif "motivation" in user_input:
        st.success("Set realistic goals, track your progress, celebrate small achievements, and remember that consistency beats perfection.")

    elif "healthy habits" in user_input:
        st.success("Healthy habits include regular exercise, balanced nutrition, proper hydration, quality sleep, stress management, and avoiding harmful substances.")

    elif "bye" in user_input or "goodbye" in user_input:
        st.success("Goodbye! Stay active, eat well, and take care of your health. See you next time!")

    else:
        st.warning("Sorry, I don't have information on that topic yet. Try asking about protein, diet, exercise, cardio, sleep, hydration, BMI, stress, or weight management.")