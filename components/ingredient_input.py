import streamlit as st

def render_ingredient_input():
    st.subheader("🥗 What ingredients do you have?")
    
    ingredients = st.text_area(
        "List your ingredients (separate with commas)",
        placeholder="e.g., rice, tomatoes, eggs, spinach",
        help="Enter ingredients you want to use in your meal",
        key="ingredients_input",
        height=100  # Set a fixed height for better appearance
    )
    
    # Center-align the button using columns
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        submit_button = st.button("Get Recipe 🧑‍🍳", type="primary", use_container_width=True)
    
    if submit_button and ingredients:
        return [i.strip() for i in ingredients.split(",")]
    return None