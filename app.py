import streamlit as st
import pandas as pd
from rag_pipeline import load_vector_db

# Page setup
st.set_page_config(page_title="AI Nutrition Assistant", page_icon="🥗")

st.title("🥗 AI Nutrition Health Assistant")

st.write("Describe what you ate today in a sentence or paragraph.")

# Load vector database
vector_db = load_vector_db()

# Load dataset
df = pd.read_csv("dataset.csv")
food_list = df["food"].tolist()

# Function to detect foods in user text
def extract_foods_from_text(user_text, dataset_foods):

    detected = []
    user_text = user_text.lower()

    for food in dataset_foods:
        if food in user_text:
            detected.append(food)

    return detected


# User input
user_input = st.text_area(
    "Example: Today I had bread and jam for breakfast, rice with chicken for lunch and chips in the evening."
)

# Analyze button
if st.button("Analyze My Diet"):

    foods = extract_foods_from_text(user_input, food_list)

    if len(foods) == 0:
        st.warning("No food detected. Please describe what you ate.")
        st.stop()

    st.subheader("Detected Foods")
    st.write(", ".join(foods))

    total_sugar = 0
    total_protein = 0
    total_fiber = 0
    total_fat = 0

    st.subheader("Food Analysis")

    for food in foods:

        docs = vector_db.similarity_search(food, k=1)
        data = docs[0].page_content

        lines = data.split("\n")

        food_name = ""
        category = ""
        sugar = protein = fiber = fat = 0
        low_alt = high_alt = ""

        for line in lines:

            if "Food:" in line:
                food_name = line.split(":")[1].strip()

            elif "Category:" in line:
                category = line.split(":")[1].strip()

            elif "Sugar:" in line:
                sugar = int(line.split(":")[1].strip())

            elif "Protein:" in line:
                protein = int(line.split(":")[1].strip())

            elif "Fiber:" in line:
                fiber = int(line.split(":")[1].strip())

            elif "Fat:" in line:
                fat = int(line.split(":")[1].strip())

            elif "Low Price Alternative:" in line:
                low_alt = line.split(":")[1].strip()

            elif "High Price Alternative:" in line:
                high_alt = line.split(":")[1].strip()

        total_sugar += sugar
        total_protein += protein
        total_fiber += fiber
        total_fat += fat

        st.markdown(f"### {food_name.capitalize()}")

        st.write("Category:", category)

        st.write("Nutrition")
        st.write("Sugar:", sugar, "g")
        st.write("Protein:", protein, "g")
        st.write("Fiber:", fiber, "g")
        st.write("Fat:", fat, "g")

        # Health risk detection
        risk = []

        if sugar > 10:
            risk.append("High sugar – Diabetes risk")

        if fat > 10:
            risk.append("High fat – Obesity risk")

        if fiber < 2:
            risk.append("Low fiber – Digestion risk")

        st.write("Health Risk Analysis")

        if risk:
            for r in risk:
                st.warning(r)
        else:
            st.success("No major health risk detected")

        st.write("Healthy Alternatives")
        st.write("Low Price Option:", low_alt)
        st.write("Premium Option:", high_alt)

        st.markdown("---")

    st.subheader("Total Nutrition Summary")

    st.write("Total Sugar:", total_sugar, "g")
    st.write("Total Protein:", total_protein, "g")
    st.write("Total Fiber:", total_fiber, "g")
    st.write("Total Fat:", total_fat, "g")

    # Diet score
    diet_score = 100 - (total_sugar + total_fat)

    if diet_score < 0:
        diet_score = 0

    st.subheader("Diet Health Score")

    st.write(diet_score, "/ 100")

    if diet_score > 80:
        st.success("Excellent healthy diet")

    elif diet_score > 60:
        st.info("Moderately healthy diet")

    else:
        st.error("Diet needs improvement")