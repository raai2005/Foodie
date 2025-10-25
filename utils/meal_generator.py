# meal_generator.py
import os
import json
import re
import streamlit as st
import google.generativeai as genai
from pathlib import Path

# Load optional nutrition data
data_path = Path(__file__).parent.parent / "data" / "nutrition.json"
try:
    with open(data_path) as f:
        nutrition_data = json.load(f)
except FileNotFoundError:
    nutrition_data = {}

def generate_meal(ingredients):
    """
    Generate a simple, healthy meal suggestion using Gemini API.
    Returns a dictionary with keys:
    'recipe_name', 'steps', 'calories', 'eco_tip'
    """
def generate_meal(ingredients, img=None):
    """
    Generate a simple, healthy meal suggestion using Gemini API.
    Accepts either ingredients (list) or img (image object).
    Returns a dictionary with keys:
    'recipe_name', 'steps', 'calories', 'eco_tip'
    """
    if not ingredients and img is None:
        return {
            "recipe_name": "No ingredients provided",
            "steps": ["Please enter some ingredients to get a recipe."],
            "calories": "N/A",
            "eco_tip": "N/A"
        }
    
    # Construct prompt for text or image
    if ingredients:
        prompt = f"""
You are a helpful AI chef. Create a simple, healthy recipe using these ingredients: {', '.join(ingredients)}.

Requirements:
1. Recipe should be 3-4 easy steps maximum.
2. Include an approximate calorie count for the entire dish.
3. Add an eco-friendly cooking tip (e.g., reducing waste, reusing leftovers).
4. Output strictly as JSON with keys:
   - "recipe_name": string
   - "steps": list of strings
   - "calories": string or number
   - "eco_tip": string

**Only output JSON. No extra explanations.**
"""
    elif img is not None:
        prompt = "Analyze the image and list the ingredients you see. Then create a simple, healthy recipe using those ingredients. Respond only with valid JSON: { 'recipe_name': str, 'steps': [str], 'calories': str, 'eco_tip': str }"

    # Configure Gemini API
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("GEMINI_API_KEY not found in environment variables")
        return {
            "recipe_name": "Error",
            "steps": ["GEMINI_API_KEY not set."],
            "calories": "N/A",
            "eco_tip": "N/A"
        }

    genai.configure(api_key=api_key)

    # Construct a clear structured prompt
    model = genai.GenerativeModel("gemini-2.5-flash")
    if img is not None:
        response = model.generate_content([prompt, img])
    else:
        response = model.generate_content(prompt)

    try:
        # Use 'gemini-1.0-flash' model (usually available for free tier)
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)

        # Access the generated text
        generated_text = ""
        if hasattr(response, "candidates") and response.candidates:
            parts = getattr(response.candidates[0].content, "parts", [])
            if parts and hasattr(parts[0], "text"):
                generated_text = parts[0].text
            else:
                return {
                    "recipe_name": "Error generating recipe",
                    "steps": ["No response from Gemini API. Please try again later."],
                    "calories": "N/A",
                    "eco_tip": "N/A"
                }

        # Extract JSON block
        json_match = re.search(r"\{.*\}", generated_text, re.DOTALL)
        if json_match:
            try:
                meal_data = json.loads(json_match.group())
                return meal_data
            except json.JSONDecodeError:
                pass

        # Fallback if parsing fails
        return {
            "recipe_name": "Error generating recipe",
            "steps": ["Unable to process the ingredients. Please try again."],
            "calories": "N/A",
            "eco_tip": "N/A"
        }
    except Exception as e:
        st.error(f"Error generating recipe: {str(e)}")
        return {
            "recipe_name": "Error generating recipe",
            "steps": ["Unable to process the ingredients. Please try again."],
            "calories": "N/A",
            "eco_tip": "N/A"
        }
