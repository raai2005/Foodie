import streamlit as st
from components.header import render_header
from components.ingredient_input import render_ingredient_input
from components.meal_results import render_meal_results
from components.footer import render_footer
from utils.meal_generator import generate_meal
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Foodie - Cook Smart, Waste Less",
    page_icon="🍱",
    layout="centered"
)

def main():
    # Render components
    render_header()
    ingredients, img = render_ingredient_input()

    if ingredients or img:
        meal_suggestion = generate_meal(ingredients, img)
        render_meal_results(meal_suggestion)

    render_footer()

if __name__ == "__main__":
    main()