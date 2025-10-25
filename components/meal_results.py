import streamlit as st

def render_meal_results(meal_data):
    if not meal_data:
        return
    
    st.subheader("🎯 Here's your personalized meal suggestion:")
    
    with st.container():
        # Display recipe name
        st.markdown(f"#### {meal_data['recipe_name']}")
        
        # Display cooking steps
        st.markdown("##### 👩‍🍳 Recipe:")
        for step in meal_data['steps']:
            st.markdown(f"- {step}")
            
        # Display calories
        st.markdown(f"##### 🔥 Calories: {meal_data['calories']}")
        
        # Display eco tip
        st.markdown("##### 🌱 Eco Tip:")
        st.markdown(meal_data['eco_tip'])
        
        # Download button
        recipe_text = format_recipe_for_download(meal_data)
        st.download_button(
            "📥 Download Recipe",
            recipe_text,
            file_name=f"{meal_data['recipe_name'].lower().replace(' ', '_')}.txt",
            mime="text/plain"
        )

def format_recipe_for_download(meal_data):
    return f"""
{meal_data['recipe_name']}
------------------
Recipe Steps:
{chr(10).join(f'{i+1}. {step}' for i, step in enumerate(meal_data['steps']))}

Calories: {meal_data['calories']}

Eco Tip:
{meal_data['eco_tip']}
    """.strip()