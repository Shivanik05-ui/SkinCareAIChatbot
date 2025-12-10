from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import joblib
import numpy as np
from diet_hormone_module import (
    get_personalized_diet,
    analyze_hormone_health,
    track_periods,
    get_combined_health_plan,
    get_hair_growth_diet,
    get_haircare_routine,
    recommend_serums
)

# --- Flask App Setup ---
app = Flask(__name__)
app.secret_key = 'shivani_skincare_secret'  # for user sessions

# Load trained AI model
model = joblib.load("model.pkl")


# ==============================
# 💆‍♀️ Skincare Advice Function
# ==============================
def skincare_advice(prediction, skin_type):
    remedies = {
        "Dry": (
            "💧 **Natural Remedies:** Apply aloe vera gel + honey daily. "
            "Use coconut oil or milk cream at night. Avoid harsh soaps.\n\n"
            "🍽️ **Diet Tip:** Add Vitamin E, Omega-3s (nuts, avocado, seeds)."
        ),
        "Oily": (
            "🌿 **Natural Remedies:** Use Multani Mitti & rose water twice a week. "
            "Apply aloe vera + lemon for oil control.\n\n"
            "🍽️ **Diet Tip:** Eat foods rich in B2 & B6 (bananas, eggs, greens)."
        ),
        "Dull": (
            "🍯 **Natural Remedies:** Honey + turmeric mask 2x weekly. "
            "Drink lemon water daily.\n\n"
            "🍽️ **Diet Tip:** Citrus fruits, tomatoes, papaya, and iron foods."
        ),
        "Healthy": (
            "✨ **Natural Remedies:** Continue hydrating & cleansing. "
            "Use rose water or cucumber juice for glow.\n\n"
            "🍽️ **Diet Tip:** Maintain balanced meals & hydration."
        )
    }

    routines = {
        "Dry": {
            "morning": "Hydrating cleanser → Aloe toner → Vitamin E serum → Moisturizer → SPF",
            "night": "Cream cleanser → Coconut oil/night cream → Lip balm"
        },
        "Oily": {
            "morning": "Foam cleanser → Tea tree toner → Oil-free moisturizer → SPF",
            "night": "Gel cleanser → Niacinamide serum → Aloe moisturizer"
        },
        "Dull": {
            "morning": "Brightening cleanser → Vitamin C serum → Moisturizer → SPF",
            "night": "Gentle cleanser → Honey mask → Night cream"
        },
        "Healthy": {
            "morning": "Mild cleanser → Hydrating toner → Moisturizer → SPF",
            "night": "Cleanser → Aloe vera serum → Light moisturizer"
        }
    }

    return {
        "condition": prediction,
        "remedy": remedies[prediction],
        "routine_m": routines[prediction]["morning"],
        "routine_n": routines[prediction]["night"]
    }


# ==============================
# 🌸 Routes
# ==============================

@app.route('/')
def home():
    return redirect(url_for('login'))


# ✅ LOGIN PAGE
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        session['username'] = name
        session['email'] = email
        return redirect(url_for('dashboard'))
    return render_template('login.html')


# ✅ DASHBOARD
@app.route('/dashboard')
def dashboard():
    username = session.get('username', 'User')
    return render_template('dashboard.html', username=username)


# ✅ CHATBOT PAGE
@app.route('/chat')
def chat():
    username = session.get('username', 'Skincare Lover')
    return render_template('chat.html', username=username)


# ✅ REMEDIES PAGE
@app.route('/remedies')
def remedies():
    return render_template('remedies.html')


# ✅ PRODUCTS PAGE
@app.route('/products')
def products():
    return render_template('products.html')


# ✅ ROUTINE PLANNER PAGE
@app.route('/planner')
def planner():
    return render_template('planner.html')


# ✅ SKIN QUIZ PAGE
@app.route('/skinquiz')
def skinquiz():
    return render_template('skinquiz.html')


# ==============================
# 🤖 AI Skin Prediction
# ==============================
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    features = np.array([[data['sleep'], data['water'], data['diet'],
                          data['pollution'], data['temp'], data['humidity']]])
    prediction = model.predict(features)[0]
    response = skincare_advice(prediction, data.get('skin_type', 'Unknown'))
    return jsonify(response)


# ==============================
# 🩸 Period, Hormone & Diet Routes
# ==============================
@app.route("/diet_plan", methods=["POST"])
def diet_plan():
    data = request.get_json()
    skin_type = data.get("skin_type")
    goal = data.get("goal")
    result = get_personalized_diet(skin_type, goal)
    return jsonify(result)


@app.route("/hormone_analysis", methods=["POST"])
def hormone_analysis():
    data = request.get_json()
    period_cycle = data.get("period_cycle")
    acne_level = data.get("acne_level")
    mood_swings = data.get("mood_swings")
    hair_loss = data.get("hair_loss")
    result = analyze_hormone_health(period_cycle, acne_level, mood_swings, hair_loss)
    return jsonify(result)


@app.route("/track_period", methods=["POST"])
def track_period():
    data = request.get_json()
    last_period_date = data.get("last_period_date")
    avg_cycle_length = int(data.get("avg_cycle_length", 28))
    result = track_periods(last_period_date, avg_cycle_length)
    return jsonify(result)


@app.route("/combined_plan", methods=["POST"])
def combined_plan():
    data = request.get_json()
    skin_type = data.get("skin_type")
    goal = data.get("goal")
    period_cycle = data.get("period_cycle", "regular")
    result = get_combined_health_plan(skin_type, goal, period_cycle)
    return jsonify(result)


# ==============================
# 💇‍♀️ HAIRCARE SYSTEM
# ==============================
@app.route('/haircare', methods=['GET', 'POST'])
def haircare():
    if request.method == 'POST':
        hair_condition = request.form['hair_condition']

        diet = get_hair_growth_diet(hair_condition)
        routine = get_haircare_routine(hair_condition)
        serums = recommend_serums(hair_condition)

        return render_template(
            'hair_results.html',
            hair_condition=hair_condition,
            diet=diet,
            routine=routine,
            serums=serums
        )

    return render_template('haircare.html')


# ==============================
# 🚀 Run the App
# ==============================
if __name__ == "__main__":
    app.run(debug=True)
