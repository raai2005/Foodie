# 🍱 FoodAI — Healthy Meal Recommender from Leftovers

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?logo=python)](https://www.python.org/)
[![Built with Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![Powered by Gemini](https://img.shields.io/badge/Powered%20by-Gemini-4285F4?logo=google)](https://ai.google.dev/)

### 💡 Your personal AI kitchen companion — helps busy professionals cook healthy meals from what’s already in their fridge.

---

## 🧠 Overview

**FoodAI** is an AI-powered mini-app built to make cooking simple, healthy, and sustainable. It’s designed for **working professionals who live alone** and often don’t know what to cook.

Simply type the ingredients you have — and FoodAI will instantly generate:

- 🥘 a **real, easy recipe** (3–4 steps max),
- 🔥 an **approximate calorie count**, and
- 🌱 a **sustainability tip** to minimize food waste.

---

## 🎯 Target Audience

👩‍💼 **Working individuals living alone**
🍳 **Beginner cooks** who want simple, quick meals
🌍 **Eco-conscious users** who care about reducing waste

---

## 🚀 Features

✅ **Ingredient-based meal generation** — Smart recipe ideas using what you have.
✅ **Simplified cooking steps** — 3–4 line recipes anyone can follow.
✅ **Calorie estimation** — Gives an approximate nutritional breakdown.
✅ **Eco tips** — Tiny actions to cook sustainably and save energy.
✅ **Streamlit interface** — Minimal, fast, responsive.
✅ _(Optional)_ Download meal suggestions as `.txt`.

---

## 🧩 Tech Stack

| Layer       | Technology              |
| ----------- | ----------------------- |
| 💬 AI Model | Google Gemini           |
| 🐍 Backend  | Python                  |
| 🌐 Frontend | Streamlit               |
| ⚖️ Optional | Nutrition mapping / API |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/FoodAI.git
cd FoodAI
```

### 2️⃣ Install Dependencies

```bash
pip install streamlit google-generativeai
```

### 3️⃣ Add Your API Key

In `app.py`, replace:

```python
import google.generativeai as genai
genai.configure(api_key="YOUR_GEMINI_API_KEY")
```

### 4️⃣ Run the App

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
FoodAI/
│
├── app.py                  # Main Streamlit file that combines all components
├── README.md
├── requirements.txt
├── .gitignore
├── .env
│
├── components/             # All UI components as separate Python files
│   ├── header.py           # Header / title / tagline
│   ├── ingredient_input.py # Input box for ingredients
│   ├── meal_results.py     # Displays AI-generated meal, recipe, calories, eco tips
│   ├── footer.py           # Footer / credits / links
│
├── utils/                  # Helper functions
│   └── meal_generator.py   # AI prompt logic / API calls
│
├── data/                   # Optional: nutrition mapping or JSON
│   └── nutrition.json
│
└── assets/                 # Optional images/icons
    └── logo.png
```

---

## 🧾 Example Use

**Input:**

```
Ingredients: rice, tomato, egg
```

**FoodAI Output:**

> 🍚 **Tomato Egg Fried Rice**
> 👩‍🍳 _Recipe:_
>
> 1. Beat the eggs and scramble lightly.
> 2. Add chopped tomatoes and cook until soft.
> 3. Mix in leftover rice, salt, and soy sauce.
> 4. Stir-fry for 3 minutes and serve hot.
>
> 🔥 _Approx. 380 calories_
> 🌱 _Eco Tip:_ Use leftover rice instead of cooking new to save water and gas.

---

## 🌱 Social Impact

- 🥦 **Reduces food waste** through creative reuse of leftovers
- 💪 **Promotes healthy eating** with balanced, quick recipes
- 💻 **Empowers busy professionals** to cook smarter, not harder
- 🌍 **Supports sustainability** through eco-friendly habits

---

## 🧰 Future Enhancements

- 📸 Ingredient image recognition (upload → detect → suggest)
- 📊 Real-time nutrition tracking using open APIs
- 🧑‍🍳 Voice-assisted cooking guidance
- 🗂️ Pantry memory for personalized recommendations

---

## 🧑‍💻 Author

**Megha Roy**
Aspiring Data Scientist | GenAI & ML Enthusiast
💼 [LinkedIn](#) 🌐 [Portfolio](#) 📧 [megha.email@example.com](mailto:megha.email@example.com)

---

## 📜 License

This project is licensed under the **MIT License** — free for learning and open-source use.
