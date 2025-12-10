# diet_hormone_module.py
from datetime import datetime, timedelta

# ====================================================
# 💆‍♀️ Skin, Diet, and Hormone Health Functions
# ====================================================

def get_personalized_diet(skin_type, goal):
    if skin_type.lower() == "oily":
        return [
            "Eat cucumbers, oranges, tomatoes, and green leafy vegetables.",
            "Avoid fried foods and excess dairy.",
            "Drink green tea and 2–3L water daily."
        ]
    elif skin_type.lower() == "dry":
        return [
            "Eat avocados, nuts, seeds, and fish (Omega-3).",
            "Drink coconut water and milk for hydration.",
            "Use olive oil in cooking."
        ]
    elif skin_type.lower() == "dull":
        return [
            "Include citrus fruits, papaya, and carrots.",
            "Have amla juice or lemon water every morning.",
            "Eat iron-rich foods like spinach and beetroot."
        ]
    else:
        return [
            "Balanced diet — fruits, proteins, greens, and water.",
            "Include vitamins A, C, and E.",
            "Avoid junk and get good sleep."
        ]


def analyze_hormone_health(period_cycle, acne_level, mood_swings, hair_loss):
    status = "Balanced"
    tips = []

    if period_cycle != "regular" or acne_level == "high" or hair_loss == "severe":
        status = "Imbalance"
        tips.append("Possible PCOD/PCOS indicators — consider hormonal checkup.")
        tips.append("Reduce sugar, increase protein, and manage stress.")
        tips.append("Include spearmint tea or flaxseed daily.")

    if mood_swings == "yes":
        tips.append("Take magnesium-rich foods like banana, spinach, and nuts.")

    return {"status": status, "recommendations": tips}


def track_periods(last_period_date, avg_cycle_length=28):
    date_obj = datetime.strptime(last_period_date, "%Y-%m-%d")
    next_period_date = date_obj + timedelta(days=avg_cycle_length)
    return {
        "last_period": last_period_date,
        "next_expected_period": next_period_date.strftime("%Y-%m-%d"),
        "cycle_length": avg_cycle_length
    }


def get_combined_health_plan(skin_type, goal, period_cycle):
    base_diet = get_personalized_diet(skin_type, goal)
    hormonal_tip = (
        "Cycle seems regular — keep following your current diet."
        if period_cycle == "regular"
        else "Cycle irregular — include flax seeds, spearmint tea, and Vitamin B6."
    )
    return {"diet": base_diet, "hormonal_tip": hormonal_tip}


# ====================================================
# 💇‍♀️ Hair Growth & Care Functions
# ====================================================

def get_hair_growth_diet(hair_condition):
    if "hair fall" in hair_condition.lower():
        return [
            "Spinach and eggs for iron & protein.",
            "Amla juice for Vitamin C.",
            "Walnuts and flaxseeds for omega-3s.",
            "Sweet potatoes for beta-carotene.",
            "Curry leaves chutney or tea twice a week."
        ]
    elif "dry" in hair_condition.lower():
        return [
            "Coconut water daily.",
            "Avocado and almonds.",
            "Fish or chia seeds for healthy fats.",
            "Drink 2–3L water daily."
        ]
    elif "dandruff" in hair_condition.lower():
        return [
            "Pumpkin seeds and yogurt (zinc & probiotics).",
            "Lemon water morning detox.",
            "Green leafy veggies to reduce oil imbalance."
        ]
    else:
        return [
            "Balanced diet with fruits, proteins & greens.",
            "Maintain 7–8 hours of sleep.",
            "Include biotin-rich foods like eggs and nuts."
        ]


def get_haircare_routine(hair_condition):
    if "oily" in hair_condition.lower():
        return {
            "Monday": "Light oiling with aloe vera or jojoba oil.",
            "Tuesday": "Wash with mild shampoo (WishCare Apple Cider Vinegar Shampoo).",
            "Thursday": "Hair mask (multani mitti + aloe vera).",
            "Saturday": "Wash with sulfate-free shampoo.",
            "Sunday": "Scalp massage with onion oil (The Body Care)."
        }
    elif "dry" in hair_condition.lower():
        return {
            "Monday": "Coconut oil massage overnight.",
            "Wednesday": "Wash with moisturizing shampoo (WishCare Argan Oil).",
            "Friday": "Apply banana + honey mask.",
            "Sunday": "Serum: WishCare Hair Growth Serum or The Body Care Keratin Serum."
        }
    else:
        return {
            "Monday": "Oil scalp with castor + coconut mix.",
            "Wednesday": "Wash & condition (WishCare Biotin Shampoo).",
            "Friday": "Aloe vera gel on scalp for cooling.",
            "Sunday": "Apply serum & rest hair from heat tools."
        }


def recommend_serums(hair_condition):
    if "frizzy" in hair_condition.lower():
        return [
            "WishCare Argan Hair Serum.",
            "The Body Care Keratin Smooth Serum."
        ]
    elif "hair fall" in hair_condition.lower():
        return [
            "WishCare Hair Growth Serum.",
            "The Body Care Onion & Black Seed Serum."
        ]
    else:
        return [
            "WishCare Biotin Boost Serum.",
            "The Body Care Vitamin E Nourishing Serum."
        ]
