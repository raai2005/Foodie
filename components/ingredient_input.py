import streamlit as st

def render_ingredient_input():
    st.subheader("🥗 What ingredients do you have?")
    input_mode = st.tabs(["Text", "Image", "Voice (coming soon)"])

    ingredients = None
    img = None
    submit_button = False

    with input_mode[0]:
        ingredients = st.text_area(
            "List your ingredients (separate with commas)",
            placeholder="e.g., rice, tomatoes, eggs, spinach",
            help="Enter ingredients you want to use in your meal",
            key="ingredients_input",
            height=100
        )
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            submit_button = st.button("Get Recipe 🧑‍🍳", type="primary", use_container_width=True)

    from PIL import Image
    import io
    with input_mode[1]:
        st.markdown("**Take a photo of your ingredients:**")
        img_file = st.camera_input("Capture ingredients", key="camera_input")
        pil_img = None
        if img_file is not None:
            pil_img = Image.open(img_file)
            st.success("Image captured! Generating recipe...")
            return (None, pil_img)

    with input_mode[2]:
        st.info("Voice input will be available in a future update.")

    # Return both ingredients and image for downstream logic
    if submit_button and ingredients:
        return ([i.strip() for i in ingredients.split(",")], None)
    if img is not None:
        return (None, img)
    return (None, None)